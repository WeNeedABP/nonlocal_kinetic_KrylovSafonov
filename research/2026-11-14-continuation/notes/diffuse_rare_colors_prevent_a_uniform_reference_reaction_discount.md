# Diffuse rare colors prevent a uniform reference-reaction discount

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **DRC**, version 1.
Status: complete frozen-reference countertest. It is not a native
failure family or a counterexample to the regularity target.

The squared posterior does not upgrade the global mean chi bound to
a further 1/z discount proportional to the rarer color mass. Diffuse
rare colors collect the reference kernel's local logarithmic mass,
which a test with two point atoms misses.

## 1. The tempting inequality and the exact kernels

Use the complete stable reference kernels from CBR/RWB,

    K_a(y)=int_a^infinity p_b(y)db/b,
    k(y)=<y>^(-m_k),
    L_a(y)=K_a(y)k(y),
    J_a(y)=chi(y)L_a(y),
    chi(y)=m_k |y|^2/(1+|y|^2).

Write Z_a=log(1/a) and restrict a to a sufficiently small positive
range. The proposed all-prior estimate would be

    int (J_a*mu)(x)
          [(L_a*nu)(x)/(L_a*mu+L_a*nu)(x)]^2 dx
                                               <=C nu(R^d), (DRC1)

with C independent of a and of the two positive finite measures.
The ratio is the exact squared binary posterior. Every stable age
and every spatial tail in L_a,J_a are retained.

## 2. Fixed smooth separated shapes

Choose nonnegative C_c^infinity probability densities f_0,f_1 with
supports in two fixed disjoint balls whose distance is positive.
Choose a smaller ball E inside the support of f_1 and constants
rho_*>0, r_*>0 such that

    f_1(x-y)>=rho_* for x in E and |y|<=r_*.

Set

    mu(dx)=f_0(x)dx,
    nu_a(dx)=Z_a^(-1) f_1(x)dx.                       (DRC2)

On E, the displacement from the support of f_0 stays in a compact
annulus away from zero. The full Green kernel has a positive finite
limit there as a decreases to zero, uniformly on that annulus.
Equivalently, its upper bound follows from K_a<=C|y|^(-d), and
a fixed positive reference-age interval supplies the lower bound.
The fixed k and chi are positive on the same annulus. Consequently

    L_a*mu<=C_0,        J_a*mu>=c_0>0 on E,            (DRC3)

uniformly for small a.

The inner mass is logarithmic:

    int_(|y|<=r_*) L_a(y)dy>=c Z_a.                  (DRC4)

Indeed k has a positive lower bound on that ball. For all b in a
fixed small interval [a,b_*], the stable probability of that ball
is bounded below, and integration db/b gives the stated logarithm.
It follows from DRC2 and the plateau bound on f_1 that

    L_a*nu_a>=c_1>0 on E.                            (DRC5)

DRC3--5 give a structural positive lower bound on the exact squared
posterior throughout E. Therefore the left side of DRC1 is at least

    c_0 |E| [c_1/(C_0+c_1)]^2>0,                    (DRC6)

while its proposed right side is C/Z_a, which tends to zero.
This disproves DRC1 even with fixed smooth compact shapes and
only a scalar rare-color mass varying with a.

## 3. Consequence for the normalized reaction, with scope retained

Normalize the reference by C_a=L_a/Z_a, as in the comparable fine
clock of CBR. Let p_0=C_a*mu, p_1=C_a*nu_a, u=p_1/(p_0+p_1),
and q_i=(J_a/Z_a)*mu_i. The full reaction risk is

    T_chi=int q_0 u^2+q_1(1-u)^2.

Its first nonnegative term and DRC6 give

    T_chi>=c/Z_a,
    min(mu(R^d),nu_a(R^d))=1/Z_a.                    (DRC7)

Thus no universal bound T_chi<=C min(P_0,P_1)/Z_a is available.
The mean identity int C_a chi=O(1/Z_a) and the full squared
posterior are both consistent with DRC7. The reaction can be
of the same order as the entire rare color mass.

These are frozen raw focal priors. If converted to the physical
output F=X+tau(V+Y), the fixed separated shapes above live in the
rescaled coordinate F/tau. They are not claimed to be original
product-source descendants with the synchronized native field,
fixed birth strip, and opposite-anchor hypotheses. In particular
PCR's additive-row product-source conditional estimate is not
contradicted: its Student initial velocity and terminal ground
fill precisely the focal gaps used by this test.

The result excludes the proposed purely reference-kernel route to
that rare-color discount. A native estimate would have to use
additional actual-law or same-field structure.

Exact dependencies: CBR `814078e9ba9d8ed1943d40ed4591b8f03121b960`;
RWB `f1dcea6c868fc8876b22889db10fe117d922fe9a`;
PCR `d9f077dc7d1bc9fd935999650ef2f0d5fc91e733`.

Provenance: /root/repo_setup proposed testing DRC1 and independently
found the same diffuse-gap obstruction. This author first tested
mass Z_a^(-1/2), then used repo_setup's sharper Z_a^(-1) choice to
record the normalized reaction scale in DRC7. One coordinated
countertest is saved here; no duplicate note was written.
