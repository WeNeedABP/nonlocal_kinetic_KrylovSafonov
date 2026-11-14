# Product sources with additive rows have small conditional reference reaction

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **PCR**, version 1.
Status: positive, all-tail special-case estimate. Independent audit requested.
The general measurable phase-dependent row and the conservative feedback
population are not covered.

RWB only bounds the population mean of its reaction selector by C/z.
It does not establish a conditional bound. This note proves that stronger
conditional bound for the actual ORIGINAL product-source population when
the physical jump row depends on time and mark only. Thus a proposed
rare-parent countercalibration using constant q and literal product sources
cannot use an order-one conditional reaction selector. The proof retains
the terminal native ground and arbitrarily young source cohorts.

## 1. A complete-kernel weighted moment

Use CBR/RWB exactly:

    m=d+sigma,  r_0(v)=c<v>^(-m),  g(v)=epsilon_0 r_0(v),
    k(y)=<y>^(-2m-2),  a=A tau,  z=log(tau_*/tau),
    C_tau(y)=K_a(y)k(y)/z,
    H_tau(y)=chi(y)C_tau(y),
    chi(y)=(2m+2)|y|^2/(1+|y|^2).

Take the same fixed fine range 0<tau<=H<tau_* as CBR, with its structural
positive lower bound on the mass of C_tau in a fixed ball. Then

    int H_tau(y)<y>^(2m)dy<=C/z,
    int_(|y|<=1) C_tau(y)dy>=c>0.                     (PCR1)

For the first assertion use the full estimate K_a(y)<=C|y|^(-d).
Near zero the factor chi is O(|y|^2), so the radial majorant is C r.
At infinity, k<y>^(2m) is O(r^(-2)), so the radial majorant is C r^(-3).
Both are integrable uniformly in a. The second assertion follows from
the same positive inner reference-age mass as CBR4; any remaining compact
tau range has a positive minimum. No reference tail or physical mark is
discarded.

## 2. A translation-moderate focal prior implies the conditional bound

Let rho_i(f) be a nonnegative density of the physical focal coordinate
F_0=X+tau V under g(V)M_i. Suppose, at this tau, that

    rho_i(f-tau y)<=C_0<y>^(2m)rho_i(f),
    rho_i(f-tau y)>=c_0 rho_i(f) for |y|<=1.           (PCR2)

These inequalities may hold componentwise with the same constants and
then be integrated over any positive mixture. Zero components cause
no problem. The reference output and reaction densities are exactly

    p_i(f)=int C_tau(y)rho_i(f-tau y)dy,
    q_i(f)=int H_tau(y)rho_i(f-tau y)dy.

PCR1--2 give q_i<=C rho_i/z and p_i>=c rho_i. Consequently

    0<=c_i^chi(f):=q_i(f)/p_i(f)<=C/z                 (PCR3)

where p_i>0; use the RWB zero convention elsewhere. In particular

    lambda(f)=u c_0^chi+(1-u)c_1^chi<=C/z,
    A_i(x,v)=int C_tau(y)r_i(x+tau(v+y))lambda(...)dy
                                                        <=C/z. (PCR4)

The exponent 2m in PCR2 is specific to the product of the initial
Student density and the terminal native Student ground. Replacing that
product by an unweighted initial law would miss a ground factor.

## 3. Verification for actual additive-row product-source cohorts

Assume the physical original-even row is q(t,w), independent of x and v,
and stays in the same structural ellipticity interval. Its additive
velocity increment process L has deterministic time-dependent jump law
and is independent of the velocity freshly sampled at a literal source.
Consider a source at time s with phase law

    m_{s,i}(dx_0) r_0(v_0)dv_0,

and let b=t-s>=0 be its physical age. Conditional on the entire additive
increment realization after s,

    V_t=v_0+L_b,
    X_t=x_0+b v_0+J_b,
    F_0=x_0+(b+tau)v_0+J_b+tau L_b,

where J_b=int_0^b L_r dr. Every actual physical mark remains in L and J.
Fixing x_0 and this increment realization, the receiving-g focal density
is

    rho(f)=(b+tau)^(-d)r_0(v_f)g(v_f+L_b),
    v_f=[f-x_0-J_b-tau L_b]/(b+tau).                 (PCR5)

The standard elementary Student ratio

    <v>^(-m)/<v+h>^(-m)<=C_m<h>^m

holds uniformly in v and h, and also with v and v+h exchanged.
Under f -> f-tau y, the velocity argument in both factors in PCR5
changes by -tau y/(b+tau), whose length is at most |y|. Hence PCR2
holds for PCR5 with structural constants, uniformly in b, x_0, the
entire increment realization and its terminal L_b. Integrating these
pointwise positive inequalities over increments, x_0, all source
times, and any nonnegative source intensities proves PCR3--4 for the
complete original product-source population.

This includes b=0, arbitrary spatial source measures, and immutable
colors selected before the fresh product velocity. The terminal ground
g(V_t) is explicitly retained inside PCR5, so the argument does not
assume independence of that terminal ground and the physical increments.

## 4. Exact implication for a frozen decoder, and its limits

For any bounded nonnegative spatial decoder error e_i(X), CRR13 gives
the exact source-minus-uniform-death work

    W_rep(e)=beta sum_i P_i Cov_(mu_i/P_i)(e_i,A_i),
    mu_i=g M_i,  beta=4/(m_tau tau).

On a population satisfying PCR4, positivity and the retained death term
imply the valid one-sided estimate

    W_rep(e)<=C/(tau z) sum_i int e_i dmu_i.           (PCR6)

This is a local estimate evaluated on the ORIGINAL additive-row
product-source population. It is not a proof that the new CRR population
continues to satisfy PCR2 or PCR4 after its selected replacements. The
source RWB6 is no longer a fresh independent r_0 velocity sample, and
its output selector must not be removed from its joint law.

Even when PCR6 applies, its integral clock is log z. A direct Gronwall
argument therefore permits a power of z and is not a uniform native
fine-budget transfer. The note proves a genuine conditional estimate,
not the full remaining linear-d_j field-work statement.

For a general phase-dependent row q(t,x,v,w), conditioning on its jump
increments does not leave a fresh independent Student v_0: the law of
those increments depends on v_0 through the physical path. PCR5 with
an independent increment mixing measure is then unavailable. Neither
the native posterior-spread results nor the mean identity RWB4 alone
supplies PCR2. This is the precise restriction of the argument.

Exact dependencies:

- CBR v1, `814078e9ba9d8ed1943d40ed4591b8f03121b960`.
- RWB v1, `f1dcea6c868fc8876b22889db10fe117d922fe9a`.
- CRR v1, `746615eb0613fe12b861fc2901f33e0bea924a6e`.
- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`.

Provenance: root proposed testing a rare erroneous parent against an
actual constant-q product-source state. The present proof shows why
that specific test cannot create an order-one conditional reaction
selector. It does not rule out phase-dependent-row or selected-source
countertests, and it does not assert a counterexample to the native
research target.
