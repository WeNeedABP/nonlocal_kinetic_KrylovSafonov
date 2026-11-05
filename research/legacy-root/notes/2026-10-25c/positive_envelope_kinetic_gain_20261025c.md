# Positive-envelope kinetic integrability gain without weight regularity

Date: 2026-10-25. Derivation by `/root/radial_physical_entropy` from the
positive-mollifier observation of `/root`.
Status: complete abstract auxiliary candidate; independent audit requested.

## PEG1. Statement

Fix 0<s<1, d>=1, a finite time interval I=(a,b), and R<infinity. Let
f,g be nonnegative functions on I x R_x^d x R_v^d satisfying

    0<=f<=g,
    f in L2_(t,x)H_v^s,
    g in L-infinity_t L2_(x,v),
    Tg=H in L2_(t,x)H_v^(-s),

and assume g has L2 weak traces g_a,g_b. Put

    N=||f||_(L2_(t,x)H_v^s)+||g||_(L-infinity_t L2)
       +||H||_(L2_(t,x)H_v^(-s))+||g_a||_2+||g_b||_2.

Then there is a p>2 and C depending only on d,s,R,|I|,p such that

    ||f||_(Lp(I x R_x^d x B_R))<=C N.                      (PEG1.1)

One explicit admissible range is 2<p<q_star, where

    beta=s/[2(1+s)], p0=2+2beta/d, m=d+1,
    q_star=2+2s(p0-2)/(m p0+2s)>2.                        (PEG1.2)

In particular this applies to g=q(t,x,v)f for ANY measurable q with
1<=q<=kappa whenever the displayed equation, energy, and traces are
available. No derivative of q and no independence of t or x is used.
The equation for g is an assumption, not a consequence of boundedness
of q. The stronger envelope formulation 0<=f<=g is all the proof needs.

## PEG2. Integrability of the mollified envelope

Let S_epsilon be convolution in velocity with a nonnegative smooth
probability mollifier supported in B_epsilon, 0<epsilon<=1. Apply the
endpoint velocity-averaging estimate CIW3, proved in
`common_invariant_weight_holder_20261025c.md`, to the mollifier centered
at each v in B_(R+2). Its C1 norm is <=C epsilon^(-d-1). Integration
in the centers yields

    ||S_epsilon g||_(L2_(t,v in B_(R+2)) H_x^beta)
                                    <=C epsilon^(-m)N.     (PEG2.1)

The only temporal-boundary inputs in CIW3 are the stated L2 traces.
Their Fourier endpoint sources explain the positive exponent beta above.

Let chi(v) be a smooth cutoff equal to one on B_R and supported in
B_(R+1). Velocity convolution and its derivative bounds give

    ||chi S_epsilon g||_(L2_(t,x) H_v^beta)
                  <=C epsilon^(-beta)||g||_2,
    ||chi S_epsilon g||_(L-infinity_t L2)<=C||g||_(L-infinity_t L2).

Here ||g||_2<=|I|^(1/2)N. Since beta<m, PEG2.1 and the Fourier comparison
of separate x,v multipliers control L2_t H_(x,v)^beta by
C epsilon^(-m)N. Sobolev embedding in dimension 2d and interpolation
with L-infinity_t L2 give

    ||chi S_epsilon g||_(Lp0)<=C epsilon^(-m)N.             (PEG2.2)

The sharper power epsilon^(-2m/p0) is available but unnecessary.
The exponent p0=2+2beta/d follows by choosing the spatial interpolation
parameter 2/p0 and then integrating its squared Sobolev norm in time.

## PEG3. Positive domination and the level-set optimization

The fractional mollification bound is

    ||f-S_epsilon f||_2<=C epsilon^s||f||_(L2_(t,x)H_v^s).
                                                               (PEG3.1)

Positivity of the mollifier and f<=g imply S_epsilon f<=S_epsilon g.
For every L>0 the set {f>2L}, restricted to v in B_R, is contained in

    {|f-S_epsilon f|>L} union {S_epsilon g>L}.

Chebyshev, PEG2.2, and PEG3.1 therefore give

    |{f>2L}|<=C L^(-2)epsilon^(2s)N^2
                              +C L^(-p0)epsilon^(-m p0)N^p0.
                                                               (PEG3.2)

If N=0 the claim is immediate. Otherwise let L=N y with y>=1 and choose

    epsilon=y^(-(p0-2)/(m p0+2s)).

The two powers of y in PEG3.2 are equal, giving

    |{f>2Ny}|<=C y^(-q_star).                              (PEG3.3)

For thresholds less than 2N use the ordinary L2 bound, which follows
from f<=g and the finite time interval. Layer cake then gives, for
2<p<q_star,

    integral f^p
      <=C_p[N^2 integral_0^(2N) L^(p-3)dL
                    +N^q_star integral_(2N)^infinity L^(p-1-q_star)dL]
      <=C_p N^p.

This proves the homogeneous estimate PEG1.1. No norm independent of f,g
is introduced, so the gain is compatible with small level-set energy
arguments. This homogeneity is what a direct rough-denominator quotient
estimate can lose.

## PEG4. What is and is not supplied for moving invariant weights

For a fixed common q(v), CIW supplies all inputs by its weighted energy
solution construction and equality T(qF)=qLF+qH0. PEG gives an alternative
to the quotient step CIW4 and even allows a more general measurable weight.

For q depending on (t,x), a formal equality would contain (Tq)F. A bound
on Tq can make that source an L2 term, but boundedness of q alone does not.
Moreover, constructing an energy solution and proving comparison for a
moving rough weight requires a justified weighted time/transport chain;
the fixed-q mollification argument does not commute with a general q.
None of those additional interfaces is asserted here. The original target
has not been reduced to PEG's hypotheses, so PEG is an auxiliary regularity
mechanism, not a proof of that target.
