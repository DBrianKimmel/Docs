// Name:     RelayP.js
// Updated:  2023-06-25
// Control the relay that turns on the front drip relay.

var NAME = "Pool Fill";
var CHART_ON  = 0.80;
var CHART_OFF = 0.02;

var START_HOUR = 'StartHour';
var END_HOUR = 'EndHour';
var RUN_TIME = 'RunTime';
var INTERVAL_HOURS = 'Interval';
var SWITCH_STATUS = 'Switch';
var RELAY_STATUS = 'Relay';
var POOL_LEVEL = 'PoolLevel';  // Bool
var RELAY_ON  = 1;
var RELAY_OFF = 0;
// Turn this on if the pool level sensor breaks.
var IGNORE_POOL_LEVEL = false;

var l_date   = new Date();
var l_hour   = l_date.getHours();
var l_minute = l_date.getMinutes();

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

var l_level = flow.get(POOL_LEVEL);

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
    msg.payload.Zone     = 'Pool';
    node.send([null, msg, null, null]);
}
function build_and_send_chart_message(p_msg) {
    var msg = {};
    msg.topic  = NAME;
    msg.series = NAME;
    msg.label  = NAME;
    msg.payload = p_msg;
    node.send([null, null, msg, null]);
}
function build_and_send_debug_message(p_msg) {
    var msg = {};
    msg.topic = 'Debug Message';
    msg.source = 'Relay P';
    msg.level = flow.get(POOL_LEVEL);
    msg.switch = flow.get(SWITCH_STATUS);
    msg.relay = flow.get(RELAY_STATUS);
    msg.payload = p_msg;
    msg.status = NAME + ' Relay: ' + l_relay;
    node.send([null, null, null, msg]);
}

// Turn drip on
function turnRelayOn(pType) {
    if (l_relay !== true) {
        build_and_send_chart_message(CHART_OFF);
        build_and_send_chart_message(CHART_ON);
    }
    build_and_send_control_message(RELAY_ON);
    build_and_send_mqtt_message('On');
    flow.set(RELAY_STATUS, true);
    build_and_send_debug_message('On ')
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
    build_and_send_debug_message('Off ')
    node.status({fill:"red", shape:"ring", text: NAME + " - OFF."});
}

// node.warn('Topic: ' + msg.topic );

// Main
//
// These are the various connections to the input of this node.
// We need to sort them out and act appropriately
//
switch (msg.topic) {

// 2022-03-12
//  - we have a stable pool level reading at this point.
// now there is no need to turn on the fill relay if the pool is already full.
// so add new logic to turn on only if pool-level is low
    case 'Schedule':
        if (msg.payload.config.payload.command === 'on') {
            if (l_level !== true) {
                turnRelayOn("Schedule/Was Low")
            } else {
                if (IGNORE_POOL_LEVEL) {
                    turnRelayOn("Schedule/Ignore Level")
                } else {
                    turnRelayOff("Schedule/Don't Ignore Level");
                }
                turnRelayOff("Schedule/Already Full")
            }
        } else {
            turnRelayOff("Schedule");
        }
        break;

// This is the manual override switch.
    case 'Switch':
        if (msg.payload === true) {
            turnRelayOn("Manual");
        } else {
            turnRelayOff("Manual");
        }
        break;

// Allow a MQTT message to control the filling (not used yet)
    case 'Mqtt':
        if (msg.payload === 'On') {
            turnRelayOn("Mqtt");
        } else {
            turnRelayOff("Mqtt");
        }
        break;

// Does NOT control filling function.
// Used to update the dashboard chart of the pool level status.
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
        break;

// Add a failsafe that turns off the filler after 20 minutes or so.
}

// ### END DBK