# a press of the second button under integration 4.0's event names, its start only (a sleeping device can deliver either half):
# it redraws (*Blueprint mechanics*, *Button feedback (LED flash)*)
exec(open(__import__('os').environ['EP_ROOT'] + '/scen/med_two_press4.py').read())
ts.attributes = {'event_type': 'press_start'}
STATES['event.y']['attributes'] = {'event_type': 'press_start'}
