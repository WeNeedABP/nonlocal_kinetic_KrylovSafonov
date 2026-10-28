# Full-class one-sided cutoff: exact gain and unresolved uniformity

Date: 2026-10-28. Author: `/root/reset_trace`. Status: proved auxiliary
identities and limitations of the displayed entropy-growth certificate.
This does not prove failure of the target estimate, or of every use of
one-sided envelopes. The unrestricted target remains open.

Inputs are SNR's whole-velocity full-time kinetic inf-envelope, UAT
`reset_trace_nonproduct_ui_residual_transfer.md` (9ea06b7ab3d690239d19ac7988881fb02d09a5ce),
the EAD entropy bound, and the explicit recurrence CB3--CB6 in
`conditional_holder_bridge.md`. The latter was reread in full. Its
conditional argument is not being upgraded to an unconditional theorem.

## FEC1. The useful cutoff is the upper ellipticity constant

Let 0<sigma<2 and nu(dw)=|w|^(-d-sigma)dw. Write the physical operator
with its half-centered normalization. Let W_eta be the fixed-parameter
inf-envelope of a bounded nonnegative full-class supersolution. On an
interior comparison region it is Lipschitz and semiconcave, with upper
velocity Hessian bound C_eta. Its nonnegative mollifications U_delta
inherit that upper bound, uniformly in delta. By UAT3, at fixed eta,

    T U_delta >= M^- U_delta - H - R_delta,
    0 <= R_delta <= C'_eta,
    ||R_delta||_L1(K) -> 0.                            (FEC1.1)

Only the fixed-control reverse-Fatou proof is used here. No uniform
nonlinear Jensen estimate is assumed.

Take the receiving-nonnegative velocity cutoff G_delta=chi U_delta
from UAT4: chi=1 near the stopping region, 0<=chi<=1, and chi has
compact velocity support. At comparison bases G_delta=U_delta,
T G_delta=T U_delta, and M^-G_delta<=M^-U_delta. Set

    k_min(z,w)=lambda if delta_w G_delta(z)>=0,
               Lambda otherwise.

For small epsilon, replace k_min by Lambda on |w|<epsilon. Denote the
result by k_epsilon. Then, EXACTLY,

    L_(k_epsilon)G_delta-M^-G_delta
      = (Lambda-lambda)/2
          int_(|w|<epsilon) (delta_w G_delta)^+ nu(dw)
      <= C C_eta epsilon^(2-sigma).                   (FEC1.2)

The relevant small receivers lie where chi=1. Thus C_eta in this bound
is independent of delta. The choice Lambda is essential: replacement
by lambda pays negative second differences, for which semiconcavity
provides no pointwise lower quadratic bound uniform in delta.

There is no hidden infinite logarithmic tail cost. If comparison base
velocities and supp(chi) lie in B_R0, then |w|>2R0 gives
delta_w G_delta=-2G_delta<=0. Hence k_min=Lambda there (choose Lambda
at zero differences as well). The modified coefficient differs from
the constant Lambda only on the fixed annulus

    epsilon <= |w| <= 2R0.

It has an explicit additive Lambda-small-jump plus finite-proposal
construction. Its logarithmic square budget satisfies

    B_epsilon <= (Lambda-lambda)^2 |S^(d-1)|
                         log(2R0/epsilon).            (FEC1.3)

The selected law is therefore admissible for EAD with a certified
entropy bound H_epsilon<=C[1+log(2R0/epsilon)]. All these constants are
uniform in delta at fixed eta,epsilon. UAT's same-law splitting can
absorb R_delta by taking delta to zero at those fixed parameters.

What remains in stopped comparison is the nonvanishing source debit
C C_eta epsilon^(2-sigma), in addition to H. Sending delta to zero
does not remove this debit.

## FEC2. Two quantitative obligations remain

First, to use the resulting growth estimate on the original g, the
high set of W_eta must retain a prescribed amount of the high set of
g. Qualitative local uniform convergence as eta decreases provides
this for each individual continuous g. It supplies no uniform eta
for an arbitrary bounded family.

Second, even at fixed eta, the debit in FEC1.2 has to be smaller than
the growth threshold supplied for the epsilon-cutoff class. EAD's
finite entropy for each epsilon, followed by qualitative growth for
each such class, does not imply

    C C_eta epsilon^(2-sigma)
         < c_growth(H_epsilon).                       (FEC2.1)

Both sides vary when epsilon decreases. A proof cannot first send the
cutoff debit to zero while silently holding its entropy-growth constant
fixed. The actual optimal growth constant might be much better than
the present certificate; no adverse upper bound on that optimum is
claimed below.

## FEC3. Fixed inf-envelopes do not preserve large high sets geometrically

In one spatial coordinate let

    g_m(t,x,v)=sin^2(pi m x_1).

On a spatial box of integral-period length, {g_m>=1/2} occupies half
the volume. For any base choose a nearest zero by a pure x_1 group
shift of magnitude at most 1/(2m). Such a shift leaves time and
velocity unchanged. With the quadratic envelope penalty |q|^2/(2eta),

    0<=W_(eta,m)<=1/(8 eta m^2)                       (FEC3.1)

throughout any fixed interior box, for m sufficiently large. Therefore
the half-volume high set can disappear under any fixed eta.

This is only a geometric example: g_m is NOT asserted to satisfy the
kinetic supersolution inequality with a uniform source. It isolates
the missing PDE-dependent input. It cannot be used as a counterexample
to the research target.

## FEC4. The sharp-profile modulus pays the envelope only at an exponential scale

Suppose, on the relevant compact group-shift neighborhood, a function
has the explicit modulus

    |g(q circle z)-g(z)| <= C |q|^beta,
    0<beta<2.

For the quadratic envelope the exact scalar optimization gives

    0<=g-W_eta
      <= sup_(h>=0) [C h^beta-h^2/(2eta)]
      = (1-beta/2) C (beta C eta)^(beta/(2-beta)).      (FEC4.1)

Indeed the maximizing h obeys h^(2-beta)=beta C eta.
When the modulus is initially stated only locally, boundedness confines
all winners to that neighborhood for sufficiently small eta; the same
estimate then applies. On compact sets, STF's sharp same-time alpha
modulus and its temporal extension give such a bound with the smallest
Euclidean exponent beta=alpha/(1+sigma), and the corresponding compact
modulus constant. Keeping that constant bounded, obtaining a fixed
small amplitude error by this certificate generally calls for eta of
exponential order exp(-c/alpha), up to polynomial factors in alpha.

Since the usual envelope Hessian certificate is C_eta=O(eta^(-1)),
a fixed small cutoff debit can then be obtained by epsilon a suitable
power of eta. This makes the available entropy certificate of order
1/alpha. These observations are upper-bound choices, not necessary
lower bounds on the actual modulus, Hessian, or entropy of a particular
sharp profile.

## FEC5. The saved entropy-to-growth certificate does not close these scales

The entropy split used to certify a small projected occupation is of
the form

    M q + H_epsilon/log M <= c0,

where c0>0 is the fixed occupation threshold and q is a normalized bad
set volume. Any q certified by this PARTICULAR numerical expression
satisfies log M>=H_epsilon/c0 and

    q <= c0 exp(-H_epsilon/c0).                       (FEC5.1)

Structural volume factors merely change constants. Thus CB3's
high-density deficit mu, if certified using only this entropy bound,
can be forced to be exponentially small in the supplied bound.

CB5 then uses the explicit recurrence

    a_m=((m+1)/m)(1-c1 mu)<1,
    e_(k+1)<=a_m e_k+C1 b^k,
    e_k<=C2 q_rec^k,
    q_rec>max(a_m,b),
    C2 q_rec^k0<1/2,
    c_star=(2 M_level^k0)^(-1),   M_level>2.

One may and does take C2>=1. Since q_rec>=1-c1 mu,
the displayed requirement on k0 forces k0>=c/mu. Consequently this
displayed value of c_star is at most

    exp(-c/mu).                                       (FEC5.2)

Together, FEC5.1--2 allow the SAVED certificate to deteriorate doubly
exponentially in the entropy bound. Further dependence of support
probabilities and geometric radii on m can only worsen that certificate.
This is not an assertion that every proof or the true best growth
constant has such deterioration.

In particular these available bounds do not justify FEC2.1, and do
not produce an exponent beta_growth exceeding alpha when the certified
entropy is of order 1/alpha as in FEC4. A valid next step must improve
one of these interfaces: a uniform PDE-dependent envelope/high-set
estimate, a cutoff/source estimate adapted to the selected law, or a
quantitatively stronger occupation-to-growth mechanism. The upper-
ellipticity small-jump cutoff itself is correct and useful, but does
not by itself close the unrestricted problem.
