"""Check the exact complementary autocorrelations of the first pairs."""
p=q=[1]
for level in range(9):
    assert all(abs(x)==1 for x in p+q)
    for lag in range(len(p)):
        total=sum(x*y for a in (p,q) for x,y in zip(a,a[lag:]))
        assert total==(2*len(p) if lag==0 else 0)
    p,q=p+q,p+[-x for x in q]
print("9 Rudin-Shapiro pairs: every Laurent coefficient of the energy identity checked.")
