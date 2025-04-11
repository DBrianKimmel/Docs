// Control the relay that turns on the front drip relay.

// Input A = "Schedule"
// Input B = "FontDripSwitch"
// Input C = A MQTT message to turn on/off drip relay
// Input D = Chart timer (every xx minutes)
// Input = DaylightOnlySw

// Output 1 = GPIO relay control pin.
// Output 2 = To MQTT.
// Output 3 = Chart
// Output 4 = Debug

var RELAY_ON  = 1;
var RELAY_OFF = 0;
var CHART_ON  = 0.90;
var CHART_OFF = 0.06;
var NAME = "Lanai Drip";
var START_HOUR = 'StartHour';
var END_HOUR = 'EndHour';
var RUN_TIME = 'RunTime';
var INTERVAL_HOURS = 'Interval';
var SWITCH_STATUS = 'Switch';
var RELAY_STATUS = 'Relay';

var l_date   = new Date();
var l_hour   = l_date.getHours();
var l_minute = l_date.getMinutes();

// When we wake up, grab all data and create schedules for the day.
// Allow up to 24 each of on, off times.



// For information in debug and mqtt messages
var l_house  = global.get('HouseName');
var l_node   = global.get('NodeName');
var l_ip     = global.get('PublicIpV4');

// Get the times.
var l_st = flow.get(START_HOUR);
var l_rt = flow.get(RUN_TIME);
var l_in = flow.get(INTERVAL_HOURS);

var l_switch = flow.get(SWITCH_STATUS);
var l_relay  = flow.get(RELAY_STATUS);

var PREFIX   = 'pyhouse/' + l_house;
var M_TOPIC  = '/house/irrigation/status';

var mqtt_msg,
    chart_msg,
    debug_msg;

function build_and_send_control_message(p_msg) {
    var msg = {};
    msg.topic = 'Control Message';
    msg.payload = p_msg;
    node.send([msg, null, null, null]);
}
function build_and_send_mqtt_message(p_msg) {
    var msg = {};
    msg.topic = PREFIX + M_TOPIC;
    msg.payload = {};
    msg.payload.Status = p_msg;
    msg.payload.Sender = l_node;
    msg.payload.Location = NAME;
    msg.payload.System   = 'Drip';
    msg.payload.Time     = l_date;
    msg.payload.Zone     = 'Front';
    node.send([null, msg, null, null]);
}
function build_and_send_chart_message(p_msg) {
    var msg = {};
    msg.topic  = NAME;
    msg.series = NAME;
    msg.label  = NAME;
    msg.payload = p_msg;
    node.send([null, null, msg, null]);
return msg;
}
function build_and_send_debug_message(p_msg) {
    var msg = {};
    msg.topic = 'Debug Message';
    msg.payload = p_msg;
    msg.status = NAME + ' relay: ' + l_relay;
    node.send([null, null, null, msg]);
}

// Turn drip on
function turnRelayOn(pType) {
    if (l_relay !== true) {
        build_and_send_chart_message(CHART_OFF);
        build_and_send_chart_message(CHART_ON);
        build_and_send_debug_message('Turned ' + NAME + ' ON ' + pType);
    } else {
        build_and_send_debug_message('Kept ' + NAME +' ON ' + pType);
    }
    build_and_send_control_message(RELAY_ON);
    build_and_send_mqtt_message('On');
    flow.set(RELAY_STATUS, true);
    node.status({fill:"green", shape:"dot", text: NAME + " - ON."});
}
// Turn drip off
function turnRelayOff(pType) {
    if (l_relay === true) {  // Turning drip system off.
        build_and_send_chart_message(CHART_ON);
        build_and_send_chart_message(CHART_OFF);
        build_and_send_debug_message('Turned ' + NAME + ' OFF ' + pType);
    } else {
        build_and_send_debug_message('Kept ' + NAME +' OFF ' + pType);
    }
    build_and_send_control_message(RELAY_OFF);
    build_and_send_mqtt_message('Off');
    flow.set(RELAY_STATUS, false);
    node.status({fill:"red", shape:"ring", text: NAME + " - OFF."});
}

// Main

// node.warn('Topic: ' + msg.topic );
switch (msg.topic) {
    case 'Timer':
        if (msg.payload === 'on') {
            turnRelayOn('BackupTimer');
        } else {
            turnRelayOff('BackupTimer');
        }
        break;

    case 'Schedule':
        if (msg.payload.config.payload.command === 'on') {
            turnRelayOn("Schedule");
        } else {
            turnRelayOff("Schedule");
        }
        break;

    case 'Switch':
        if (msg.payload === true) {
            turnRelayOn("Manual");
        } else {
            turnRelayOff("Manual");
        }
        break;

    case PREFIX + 'control':
        if (msg.payload === 'On') {
            turnRelayOn("Mqtt");
        } else {
            turnRelayOff("Mqtt");
        }
        break;

    case 'ChartTimer':
        if (l_relay) {
            build_and_send_chart_message(CHART_ON)
        } else {
            build_and_send_chart_message(CHART_OFF);
        }
        break;

    default:
        build_and_send_debug_message('Unknown message:\nTopic: ' + msg.topic + '\n'
        + 'Payload: ' + JSON.stringify(msg.payload) + '\n');
        //debug_msg.old_topic = msg.topic;
        //debug_msg.old_payload = msg.payload;
        //debug_msg.prefix = PREFIX + 'control';
        break;
}

// ### END DBK