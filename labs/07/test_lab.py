import numpy as np
for n in [10,100]:
    a,b,c=f.split_indices(n); assert list(map(len,[a,b,c]))==[n*3//5,n//5,n//5]
    assert sorted(np.concatenate([a,b,c]).tolist())==list(range(n))
    np.testing.assert_array_equal(a,f.split_indices(n)[0])
