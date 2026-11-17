# A full stable current obstruction to a uniformly vanishing slow-ramp clock

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **RMP28**, version 2.

Version 2 adds the general smooth local-profile theorem in Sections 1A
and 3A, including two sharp regularization examples. The exact version-1
source is preserved in `versions/product_slow_ramp_full_stable_current_obstruction_v1.md`,
blob `395b175c7394ad1bfad3208cd4f13389b314b9e2`. Its audited slow-ramp
argument is unchanged.
Status: explicit same-row diagnostic with a complete limiting argument;
independent audit requested. This is NOT a counterexample to the target
or a construction of the native almost-bit profile over a time interval.

The proposed bounded-slope entropy replaces a small power near a pure
axis by a linear segment, spreading the logarithmic slope change over a
long interval. At a slowly varying midpoint its local exponent is 1/2,
not the small terminal exponent. The construction below makes the
actual full stable current sample only that midpoint. In particular,
positive stable tails cannot be discarded as a possible objection to
the construction: they are included in its exact current and limit.

## 1. Precise slow-ramp hypothesis

Let phi_n be nonnegative concave C^2 functions on (0,1), continuous and
zero at both endpoints, with finite one-sided endpoint slopes for each
n. Put

    Psi_n(r)=(1+r)phi_n(r/(1+r)), r>0.

Thus the degree-one entropy of two observed densities is
R_n(P_0,P_1)=P_0 Psi_n(P_1/P_0). Assume there are t_n tending to zero
such that, on every fixed compact interval of positive x,

    Psi_n(t_n x)/Psi_n(t_n) -> x^(1/2),
    t_n Psi_n'(t_n x)/Psi_n(t_n) -> (1/2)x^(-1/2),       (RMP1)

uniformly. It is enough to assume that the logarithmic slope
theta_n=d log(Psi_n)/d log r equals 1/2 at t_n and its derivative in
log r tends uniformly to zero in every fixed logarithmic neighborhood
of t_n. Integration gives the first limit, and multiplication by the
slope gives the second.

This precisely covers a slow logarithmic transition from the linear
axis slope 1 to a small power p_n tending to zero, at an interior point
where theta_n=1/2 and the claimed ramp derivative is O(1/M_n^2).
The theorem below is stated under RMP1; it makes no claim that every
possible bounded-slope entropy must have this particular local limit.

## 1A. More general smooth local profiles

The power limit in RMP1 can be replaced by any positive C^2 function
psi on a fixed neighborhood of 1 satisfying psi(1)=1 and psi''(1)<0,
provided the two local limits are instead

    Psi_n(t_n x)/Psi_n(t_n) -> psi(x),
    t_n Psi_n'(t_n x)/Psi_n(t_n) -> psi'(x),             (RMP1A)

uniformly on that neighborhood. Section 3A gives the exact coefficient.
Only a sufficiently small fixed delta is then used, so the global ratio
range in RMP10 stays inside the declared neighborhood. No convergence
of second derivatives of the approximating entropies is required:
C^1 local convergence of their first variations is sufficient, while
the limiting profile itself is C^2.

Two pertinent examples, with p_n tending to zero and epsilon_n tending
to zero, have t_n=epsilon_n and satisfy RMP1A:

1. The zero-preserving regularizer
   phi_n(u)=U(U+epsilon_n)^(p_n-1), U=u(1-u), has
   psi(x)=2x/(1+x), and psi''(1)=-1/2.
   The scalar map r(r+epsilon)^(p-1) is increasing and concave for
   0<p<1, so the resulting degree-one binary entropy is indeed concave.

2. The baseline-subtracted degree-one power
   phi_n(u)=(U+epsilon_n)^p_n-epsilon_n^p_n has
   psi(x)=log(1+x)/log 2, and psi''(1)=-1/(4 log 2).
   Subtracting this linear total-mass baseline preserves concavity;
   the obstruction here is its current, not loss of concavity.

For both examples, divide numerator and denominator by the common
factor epsilon_n^p_n, use U(epsilon_n x/(1+epsilon_n x))/epsilon_n
converging to x uniformly on compact positive x intervals, and apply
the elementary power limit. The corresponding derivatives converge
uniformly as well. Both examples have finite axis slopes at each n.
This extension still does not assert an obstruction for every possible
nonsmooth cutoff or for a native time-strip family.

## 2. One common full even row and fixed Fourier data

Work first in one velocity variable. Let sigma=1 and use the FULL
original measure nu(dw)=|w|^(-2)dw. Its generator S has Fourier symbol

    S exp(i m v)=-c_sigma |m| exp(i m v),
    c_sigma=integral (1-cos w)|w|^(-2)dw>0.

No mark truncation is made. Fix lambda=1, Lambda=9 and the common row

    q(v,w)=q(v)=5-4cos v.

It is smooth in v, increment-even, and takes values in [1,9]. The same
q is used for both original colors. Set

    f(v)=(1/5)cos v+cos(2v),
    0<delta<1/(1+1/5).

Use Gaussian observation with actual variance 2. On a flat periodic
background its color-zero density is one, and its relative color-one
profile is

    g(v)=1+delta G(v),
    G(v)=(1/5)e^(-1)cos v+e^(-4)cos(2v).                (RMP2)

The two observed forward sources, with the rare factor t removed from
the second one, are

    Y_0=S(g_2*q)=c_sigma 4e^(-1)cos v,
    Y_1/t=Y_0+delta H,
    H=S(g_2*(q f)).                                    (RMP3)

For a general monomial local exponent theta in (0,1), the exact
periodic entropy current divided by t^theta is

    J_theta(delta)=average{
       (1-theta)g^theta Y_0
        +theta g^(theta-1)(Y_0+delta H)}.                (RMP4)

All averages are normalized averages over one period. This formula
contains the full stable sources; it is not a second-order local
diffusion replacement.

## 3. Exact negative coefficient

The function in RMP4 is analytic in delta in a neighborhood of zero.
Its constant and first-order coefficients vanish. Direct expansion
gives

    J_theta(delta)
      =theta(1-theta)delta^2
          [ (1/2)average(G^2 Y_0)-average(G H)]
            +O(delta^3).                               (RMP5)

For clarity, with generic qbar,c,b and f=b cos v+cos2v, Gaussian
variance 2 gives A_1=e^(-1), A_2=e^(-4), and Fourier multiplication
gives the bracket in RMP5 as c_sigma times

    T=(c b A_1^2 A_2)/4
       +(b A_1^2/2)(qbar b-c/2)
       +A_2^2(qbar-cb/2).                               (RMP6)

The factor for mode 2 is 2^sigma=2; the displayed final coefficient
already includes the average of cos^2, which is 1/2. With qbar=5,
c=4, b=1/5, RMP6 is

    T=5[(23/25)e^(-8)+(1/25)e^(-6)-(1/50)e^(-2)]<0.     (RMP7)

Indeed multiplication by 10 e^8 gives a positive multiple of
46+2e^2-e^6, which is negative: for x=e^2>4,
x^3-2x-46>4^3-2*4-46=10. Thus at theta=1/2 there is a fixed
delta_0>0 such that every sufficiently small fixed positive delta
satisfies

    J_(1/2)(delta)<0.                                  (RMP8)

This existence statement follows from the strictly negative analytic
second coefficient. A numerical choice of delta is not used in the
argument. Fix any such delta once and for all in the remaining steps.

## 3A. Exact coefficient for a general local profile

For the local profile psi in RMP1A, the exact periodic limiting current
is

    J_psi(delta)=average{
       [psi(g)+(1-g)psi'(g)]Y_0+delta psi'(g)H},
    g=1+delta G.                                       (RMP8A)

A C^2 expansion at 1 gives

    J_psi(delta)=-psi''(1) c_sigma T delta^2+o(delta^2).  (RMP8B)

Indeed the coefficient multiplying Y_0 is
psi(1)-(1/2)psi''(1)delta^2 G^2+o(delta^2), and the
second term contributes delta psi'(1)H plus
delta^2 psi''(1)GH+o(delta^2). The two linear integrals vanish.
Since T<0 and -psi''(1)>0, a sufficiently small fixed delta has
J_psi(delta)<0. The rest of Sections 4--6 uses only convergence of
these first variations, the globally bounded relative color ratio,
and positivity of the limiting entropy. It therefore applies verbatim
with psi replacing sqrt and J_psi replacing J_(1/2). In particular the
full-stable obstruction covers both regularizers in Section 1A.

## 4. Finite actual priors and all tails

The flat periodic background is realized as a limit of actual finite
positive measures, not taken as an infinite-mass physical law. Let

    rho_R(v)=(1/(2R)) 1_[-R,R](v),
    mu_0^R=rho_R(v)dv,
    mu_1^(R,t)=t[1+delta f(v)]rho_R(v)dv.                (RMP9)

Both priors are finite and positive. Their observed ratio obeys

    t[1-delta(1+1/5)] <= P_1/P_0
                         <=t[1+delta(1+1/5)]           (RMP10)

EVERYWHERE, because both observations use the same positive Gaussian.
This bound includes the observation tails outside [-R,R]. Hence the
functional never samples a far pure-axis cutoff instead of the local
ramp in RMP1.

For each fixed n and t=t_n, all first variations on the compact ratio
range RMP10 are bounded. Their Gaussian backprojections are bounded
C^2 functions, so the full stable pairing is absolutely convergent.
The exact physical current is

    J_n^R=sum_i integral q(v)mu_i^R(dv)
                  S[g_2*R_(n,i)(P^R)](v).              (RMP11)

This is the ordinary generator pairing of the actual common smooth
even row. In particular every positive and negative large-mark term
is retained.

Here is a detailed justification of the flat-background limit. In a
bulk subinterval at distance l_R from the endpoints, where l_R tends
to infinity and l_R/R tends to zero, Gaussian convolution of the flat
prior and its fixed trigonometric perturbation converges to their
periodic formulas with exponentially small errors. Ratio bound RMP10
makes the entropy first variations uniformly bounded for this fixed
n. After Gaussian backprojection, their values and first two
derivatives converge uniformly on a slightly smaller bulk interval.
For the stable generator, split marks at l_R/2. The small and middle
marks are paid by this C^2 convergence and boundedness; the remaining
FULL tail has size O(l_R^(-sigma)) times the uniform bound. On the
boundary layer the Gaussian backprojections have a uniform C^2 bound,
so their stable generators are uniformly bounded and the layer's prior
mass tends to zero. The remaining integral is a long-interval average
of a periodic function and converges to its period average. This
proves RMP11 converges to the exact periodic current for Psi_n.

Now let n tend to infinity after the flat-background limit. The ratio
range in RMP10 is a fixed compact multiple of t_n. RMP1 gives uniform
convergence of the two normalized first variations:

    R_(n,0)/Psi_n(t_n) -> (1/2)g^(1/2),
    t_n R_(n,1)/Psi_n(t_n) -> (1/2)g^(-1/2).

The explicit smooth periodic sources in RMP3 may consequently be
integrated directly, giving

    lim_n lim_R J_n^R/Psi_n(t_n)=J_(1/2)(delta)<0,
    lim_n lim_R E_n^R/Psi_n(t_n)=average sqrt(g)>0.       (RMP12)

For every n one may choose a sufficiently large finite R_n. Thus
RMP12 furnishes actual finite-prior Gaussian currents satisfying

    -J_n^(R_n)/E_n^(R_n)>=c_*>0                         (RMP13)

for all sufficiently large n. The constant is independent of the
small terminal power p_n and the ramp length M_n. The Gaussian
leverage kappa=1/sqrt(2) is fixed here. Consequently a universal
bound with coefficient C[p_n+M_n^(-2)]kappa^sigma tending to zero
cannot hold for this family.

## 5. Compact support, balanced priors, and the exact native limit

The construction is not tied to growing physical support. Rescale
v=z/R in RMP9. The priors then have support [-1,1], the row becomes
q(Rv), and the Gaussian variance is 2/R^2. Stable homogeneity
multiplies the physical current by R^sigma, and the leverage
kappa^sigma is multiplied by precisely the same factor. Therefore
the normalized obstruction persists with compactly supported priors.

Balanced global bit masses alone also do not prevent the example.
In phase space place the preceding rare mixture on a fixed spatial
slice x=a. Place enough pure color-one mass, with compact velocity
support, on the separate slice x=-a to make the two initial color
masses exactly equal. Normalize both colors by their fixed total.
Velocity marks leave x unchanged. As the positive x observation
variance tends to zero, the two observed components decouple. The
pure component has zero entropy and zero entropy current; the mixed
component has the current above. Finite endpoint slopes for each n
justify dominated convergence of the Gaussian backprojected tests,
and the x floor can be chosen sufficiently small at each fixed n
and R. Thus balanced priors and fixed positive compact color cores
alone do not imply a vanishing normalized ramp clock.

There is an essential limit to this conclusion. In the mixed component
the physical colored measures overlap with rare mass of order t_n.
For the proposed schedule, t_n can be much larger than the native
almost-bit error alpha. This note does not furnish a single classical
kinetic profile F that follows the original bit with the required
transport, variation, and full jump budgets throughout a time strip.
Replacing overlapping colors by hidden disjoint microcarriers would
not by itself verify those budgets. A new estimate which uses that
full native temporal constraint could therefore still pay the ramp.
The obstruction here concerns the generic entropy-current theorem
proposed as a sufficient shortcut to that payment.

## 6. Contrast and backward copies

The construction's strict negative coefficient persists for the row
q=qbar-c cos v with qbar=(Lambda+1)/2, c=(Lambda-1)/2, and
b=c/(4qbar), for every sufficiently large fixed Lambda. Its magnitude
is asymptotic to a positive constant times Lambda. The analytic
small-delta choice can be made uniformly for c/qbar in a fixed compact
subinterval near one. Thus no contrast-independent small bound is
hidden in RMP13; taking a sufficiently large but FIXED contrast makes
the adverse physical coefficient exceed any prescribed normalization.
A backward common Gaussian heat term is nonpositive for a concave
entropy and cannot reduce this adverse physical current. Exact kinetic
covariance normalization must still be inserted when translating this
diagnostic into a particular scalar horizon inequality.

This is a newly derived full-stable stress test. The local midpoint
curvature observation was independently identified by `/root` and
`/root/receiving_exit`; `/root/material_time` and `/root/receiving_exit`
also supplied Gaussian local-diffusion seeds. The periodic common-
envelope construction above is used specifically to retain all full
stable tails and the original common row.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
