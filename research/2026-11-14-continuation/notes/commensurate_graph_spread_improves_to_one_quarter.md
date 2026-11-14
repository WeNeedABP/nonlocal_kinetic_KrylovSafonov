# The commensurate graph spread improves to one quarter

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **CGQ**, version 1.
Status: positive strengthening of CGL's proved posterior exponent.
The exact audited CGL v1 source is preserved unchanged.

Use CGL's SAME fixed prior, parent geometry, and residual model

    U=T_A(A)+T_B(B),       Y=(mA+B)/(m-1),

where A and B are independent uniform variables and U is itself
uniform on [0,1]. Then, for every unit (a,b), every z, and
0<epsilon<=1,

    P{|aU+bY-z|<=epsilon}<=C_m epsilon^(1/4).          (CGQ1)

The large-|b| part is already proved in CGL13: conditioning on B
and partitioning A into m-adic cells of length comparable to
sqrt(epsilon) gives

    P{|aU+bY-z|<=epsilon}
                             <=C_m sqrt(epsilon)/|b|.

If |b|>=epsilon^(1/4), this is at most C_m epsilon^(1/4).

If |b|<epsilon^(1/4), use the FULL marginal of U rather than its
conditional Cantor marginal. For sufficiently small epsilon the
unit-vector condition gives |a|>=1/2, while |Y|<=C_m. Thus the
small-ball event implies that U belongs to one interval of length
at most C_m(epsilon+|b|). Its probability is bounded by that
length because U is uniform. This gives C_m epsilon^(1/4).
The remaining bounded range of epsilon is covered by increasing
the constant. Independence of U and Y is neither used nor true.

Every subsequent step in CGL Sections 6--7 depends only on a
uniform residual projection bound. Their normalized affine maps,
parentwise likelihood ratios, actual posterior mixtures, and
independent-convolution argument therefore upgrade CGL3 to

    [int L 1_{|aX/h^2+bV/h-z|<=epsilon}dmu]/[int Ldmu]
                                     <=C_(A_0) epsilon^(1/4),

at EVERY 0<h<=1 and every positive likelihood satisfying CGL2.
The constants remain uniform for arbitrary independent phase
convolution and hence for the smooth finite-prefix examples.
The linear amplitude lower bound and SGL's spatial-label results
are unchanged. This is not an optimality assertion for 1/4.

This strengthening remains a frozen-prior statement. It supplies
no actual kinetic law, full native generator compatibility, or
resolution of the authoritative Holder target.

Exact dependency: CGL v1
`f5d27575512523cac3abdef2197696128e1e7d06`.
This author noticed that the small-|b| case can use the full
uniform U marginal after the independent audit of CGL v1.
