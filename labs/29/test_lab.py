m=f.train(["free cash prize","cash winner","free prize","team meeting today","project meeting","team project"],[1,1,1,0,0,0]); assert m.predict(["free cash","team meeting"]).tolist()==[1,0]
assert m.steps[0][1].ngram_range==(1,2)
