# a button event that is neither the start nor the end of a press (*Blueprint mechanics*, *Button feedback (LED flash)*: any
# other event type of a button doesn't redraw): the automation stops before it draws, and nothing flashes
exec(open(__import__('os').environ['EP_ROOT'] + '/scen/med_two_press.py').read())
ts.attributes = {'event_type': 'long_press'}
EXPECT = []
EXPECT_NO_DRAW = True
EXPECT_FLASH = []
