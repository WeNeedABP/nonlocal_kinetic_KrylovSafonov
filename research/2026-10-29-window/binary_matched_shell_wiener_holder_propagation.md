# Matched cosine shells propagate a positive Holder modulus

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** new positive estimate for an explicit all-scale coefficient
class; reconstructed by the author, independent review requested.
It propagates regularity of Fourier/Wiener terminal data. It is NOT
a bounded-data smoothing theorem and does not resolve the exact target.

The CFU frequency contraction suggested this calculation. The
`receiver_trace` agent independently identified the same matched-radius
mechanism and the two estimates below; the present note supplies their
complete weighted proof and the actual backward-law consequence.

## MWP1. Coefficient geometry and the precise result

Work in d=1 and fix 0<sigma<2. Let

    E_j={M_j^(-1)<|w|<2M_j^(-1)}

be disjoint shells, and let

    k(t,x,v,w)=a0+epsilon sum_j
                   cos(n_j x+m_j(t)v)1_(E_j)(w),
    0<epsilon<a0.                                         (MWP1.1)

Assume the deterministic phases are measurable and satisfy

    |n_j|<=C_n M_j^(1+sigma),
    |m_j(t)|<=C_m M_j.                                    (MWP1.2)

The sawtooth phases and spatial frequencies of ODF satisfy these
conditions with fixed C_n,C_m. Oddness of the n_j is unnecessary here.
The same estimate holds for every finite head, uniformly in that head,
and for the unique actual infinite law supplied by CFU in the ODF
geometry. No regularity in time or bound on the reset count enters
the estimate.

For a phase frequency theta=(xi,eta), put

    R(theta)=|eta|+|xi|^(1/(1+sigma)).

There is a structural exponent

    0<kappa<min(1,sigma,2-sigma)

such that for every deterministic time interval [s,t], every two
initial phase points z,z', and every real frequency theta,

    |E_(s,z) exp[-i theta.Z_t]
       -E_(s,z') exp[-i theta.Z_t]|
       <=C R(theta)^kappa d_k(z,z')^kappa,                 (MWP1.3)

where d_k(z,z')=|v-v'|+|x-x'|^(1/(1+sigma)). The constant and exponent
depend only on sigma,a0,epsilon/a0,C_n,C_m; they are independent of
the horizon length, shell count, phase frequencies and reset times.

Consequently, if a bounded terminal datum has a Fourier representation

    phi(z)=integral exp[-i theta.z] nu_phi(dtheta),
    integral R(theta)^kappa |nu_phi|(dtheta)<infinity,       (MWP1.4)

with nu_phi a finite complex measure, then

    [P_(s,t)phi]_(C_k^kappa)
       <=C integral R(theta)^kappa |nu_phi|(dtheta).        (MWP1.5)

This includes fixed trigonometric polynomials and fixed smooth compact
terminal data. It does not bound the right side by ||phi||_infinity.

## MWP2. A weighted free-event bound

Use CFU's notation c_sigma=integral(1-cos w)nu(dw). For terminal
(xi,eta) over a backward time interval of length L, write

    eta(u)=eta+u xi,
    R(u)=|eta(u)|+|xi|^(1/(1+sigma)),
    D(u)=exp[-a0 c_sigma integral_0^u |eta(r)|^sigma dr],
    gamma(u)=a0 c_sigma |eta(u)|^sigma.

The measure gamma(u)D(u)du on [0,L], together with its remaining
atom D(L) at L, is a probability measure: it is the first event of
this hazard, stopped at L. Let U have that stopped-event law.
For R(0)>0 set

    Y=max(1,R(U)/R(0)).

For every fixed kappa_0>0 there is a constant C_free such that

    E Y^kappa<=1+C_free kappa,
    0<kappa<=kappa_0,                                    (MWP2.1)

uniformly in xi,eta,L. In particular

    integral_0^L gamma(u)D(u)R(u)^kappa du
          +D(L)R(L)^kappa
                    <=C_kappa R(0)^kappa,
    C_kappa:=1+C_free kappa ->1.                         (MWP2.2)

Proof. Rescale u=R(0)^(-sigma)y and define

    a=eta/R(0),  b=xi/R(0)^(1+sigma).

Then |a|+|b|^(1/(1+sigma))=1. The radius ratio is
|a+yb|+|b|^(1/(1+sigma)), and the cumulative hazard is
a0 c_sigma integral_0^y |a+rb|^sigma dr. If b=0 the radius ratio
is identically one. Otherwise a threshold z>2 can only be attained
after |a+yb| reaches at least z-1. Since |a|<=1 and |b|<=1,
direct integration of the affine function gives, by that first
threshold time,

    integral_0^y |a+rb|^sigma dr
       >=[(z-1)^(1+sigma)-1]/(1+sigma).

This lower bound also holds if the affine function first crosses
zero, because that adds a nonnegative part to the integral.
Consequently

    P(Y>z)<=exp[-c((z-1)^(1+sigma)-1)],  z>2,              (MWP2.3)

with c=a0 c_sigma/(1+sigma). The stopped boundary atom obeys the
same bound: reaching that large radius without an earlier event
requires survival to its first threshold time. For 1<z<=2 use one.
Finally integrate

    E Y^kappa=1+kappa integral_1^infinity
                              z^(kappa-1)P(Y>z)dz.

The integral is uniformly bounded for kappa<=kappa_0 by the
superexponential tail, proving (MWP2.1)--(MWP2.2).

## MWP3. A weighted shell-shift bound

At a preinteraction frequency (xi,eta), let R=R(xi,eta)>0 and

    ell_j(eta)=integral_(E_j)(1-cos(eta w))nu(dw).

By (MWP1.2) and subadditivity of the power 1/(1+sigma), either
cosine shift satisfies

    R(xi plus or minus n_j,eta plus or minus m_j(t))
                                      <=R+C_*M_j,
    C_*=C_m+C_n^(1/(1+sigma)).                            (MWP3.1)

For 0<kappa<2-sigma define the finite number

    B_kappa=(1/c_sigma) integral_R
       (1-cos y)|y|^(-1-sigma)
                 [(1+2C_*/|y|)^kappa-1]dy.               (MWP3.2)

It satisfies B_kappa->0 as kappa decreases to zero. More precisely,
B_kappa<=C_shell kappa for 0<kappa<=kappa_0<2-sigma.
Near zero, the integrand is bounded by a constant times
|y|^(1-sigma-kappa_0)log(2/|y|); at infinity it is integrable
with an additional inverse power. These are valid dominated
derivative bounds.

Because M_j|w|<2 on E_j, disjointness gives

    sum_j ell_j(eta)[(1+C_*M_j/R)^kappa-1]
                 <=B_kappa c_sigma |eta|^sigma.          (MWP3.3)

Indeed dominate the sum by the integral over all marks with the
factor [(1+2C_*/(R|w|))^kappa-1], use R>=|eta|, and change variables
y=eta w. If eta=0 both sides are zero. This proves (MWP3.3)
without a counting estimate for the shell indices.

Combining it with sum_j ell_j(eta)<=c_sigma |eta|^sigma gives

    (1/2)sum_j ell_j(eta)[
       R(xi-n_j,eta-m_j)^kappa
        +R(xi+n_j,eta+m_j)^kappa]
       <=(1+B_kappa)c_sigma |eta|^sigma R^kappa.          (MWP3.4)

The scale match (MWP1.2) is essential to this proof. An arbitrary
base frequency unrelated to its shell cannot be substituted into
(MWP3.1) with a uniform C_*.

## MWP4. Close the weighted Neumann series

Let T be the positive absolute shift operator from CFU2.3, regardless
of the alternating signs in the actual characteristic equation.
On the weighted supremum space with weight W(theta)=R(theta)^kappa,
MWP3.4 and MWP2.2 imply

    ||T||_W<=q C_kappa(1+B_kappa),
    q=epsilon/a0<1.                                    (MWP4.1)

To check factors, its shell sum contributes epsilon times the right
side of (MWP3.4), while the free-event density is
a0 c_sigma |eta(u)|^sigma D(u)du. Their ratio is q(1+B_kappa).
The weighted free-event integral is then paid by C_kappa. Since
C_kappa->1 and B_kappa->0, choose a sufficiently small structural
kappa satisfying (MWP1.3)'s range and

    q_kappa:=q C_kappa(1+B_kappa)<1.                     (MWP4.2)

Now compare the two actual characteristic functions from z,z'.
Their initial difference obeys

    |exp(-i theta.z)-exp(-i theta.z')|
                             <=2[R(theta)d_k(z,z')]^kappa.

For R d_k<=1 this follows from
|xi||x-x'|+|eta||v-v'|<=(R d_k)^(1+sigma)+R d_k;
for R d_k>1 use the absolute bound two. The free initial term in
CFU's equation therefore has weighted norm at most
2C_kappa d_k(z,z')^kappa, by the boundary part of MWP2.2.

Termwise application of MWP4.1 to CFU's Neumann series gives

    ||f_z-f_(z')||_W
       <=[2C_kappa/(1-q_kappa)]d_k(z,z')^kappa.           (MWP4.3)

No unproved weighted boundedness of the unknown characteristic
difference is assumed. The unweighted series is already valid
by CFU; each of its terms separately satisfies the displayed
weighted estimate, and the resulting weighted geometric series
converges to that same pointwise solution. At theta=0 the difference
and all interaction terms vanish, so W(0)=0 is harmless.

This proves (MWP1.3). Fubini with the finite measure nu_phi then
proves (MWP1.5). All estimates also apply to each finite head with
the same constants, and to uniformly matched time smoothings of
the phase functions.

## MWP5. Actual spacetime consequence for fixed terminal data

For a fixed terminal T define

    u(s,z)=P_(s,T)phi(z).

CFU's deterministic-time Markov property and (MWP1.5) give, for
0<h<=1 and |v|<=B,

    |u(s,z)-u(s+h,z)|
       <=C ||phi||_(W_kappa)
                    [h^(kappa/sigma)+h^(kappa/(1+sigma))], (MWP5.1)

where ||phi||_(W_kappa)=integral R^kappa |nu_phi| and the constant
may depend on B. The original conditional stable increment estimate
gives E sup_(r<=h)|V_(s+r)-v|^kappa<=C h^(kappa/sigma).
Writing the position increment as hv plus the integral of that
velocity increment gives the second term and the same noise power
h^(kappa/sigma). The strict choice kappa<sigma ensures all moments
used here exist.

Together with (MWP1.5), this is a uniform Euclidean Holder estimate
with exponent kappa/(1+sigma) on bounded velocity regions for this
fixed-data class. It applies to finite-head backward solutions as
well as to the bounded expectations under the infinite law.
Classical regularity of a chosen finite approximation is separate
from this probabilistic estimate; no derivative in time of a
sawtooth coefficient was used.

## MWP6. What is and is not ruled out

In the matched ODF architecture, a sequence of finite-head backward
solutions with ONE fixed smooth terminal datum, or terminal data
with uniformly bounded norm in (MWP1.4), cannot develop a failure
of every positive Holder exponent. The constants in this statement
are independent of the number of shells and their reset times.

This is compatible with ODF's singular spatial endpoint laws. The
bound controls the dependence on the initial phase for smooth
payoffs, while a TV or bounded-data smoothing estimate would need
uniform control over a much larger test class. There is no bound
of the Wiener norm in (MWP1.4) by the terminal L_infinity norm.
High-frequency terminal data with bounded amplitude can have an
unbounded weighted Wiener norm.

The exact target allows arbitrary measurable base/mark dependence
and bounded classical solutions, and it requires constants from
the L_infinity and source bounds alone. Neither restriction is
removed here. A source term would likewise require a separately
controlled Fourier/Wiener norm for the same argument. Thus MWP
is a positive structural test of the explicit cascade and a
useful restriction on a possible classical counterexample, not
a solution of the unrestricted problem.

Exact dependencies:

- CFU, `trace_cosine_shell_fourier_uniqueness.md`, blob
  `316e2ecae8f709b4aeb392beafb5d2961febe594`, CFU2--3 and CFU5.
- ODF, `trace_odd_shell_dense_focal_actual_law.md`, blob
  `26f0baa47e3f371b0808a1996816069b6e59013d`, for its explicit
  coefficient geometry and common-kernel actual realization.
- `binary_audit_cosine_shell_uniqueness.md`, blob
  `d2fa44746bc303c2d29e8b1b46886acbc3e478db`, the independent
  source reconstruction completed before this extension.

MWP2--5 are proved above and introduce no external density or
regularity theorem.
