# a press of the second button under integration 4.0's event names, its end: it redraws as the older names do (*Blueprint
# mechanics*, *Button feedback (LED flash)*: the start and the end of a press, before and from integration 4.0)
exec(open(__import__('os').environ['EP_ROOT'] + '/scen/med_two_press.py').read())
ts.attributes = {'event_type': 'press_end'}
# the buttons' own states as integration 4.0 reports them (realism: only the trigger's event type decides the redraw)
STATES['event.x']['attributes'] = {'event_type': 'press_end'}
STATES['event.y']['attributes'] = {'event_type': 'press_end'}
