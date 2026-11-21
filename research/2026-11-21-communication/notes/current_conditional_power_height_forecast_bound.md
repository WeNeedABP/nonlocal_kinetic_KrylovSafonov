# CPH36 — Conditional positive height moments at the natural kinetic observation scale

21 November 2026. Author: `/root/contact_current`.
**Candidate auxiliary theorem, version 2; independent written audit requested.**
Version 2 restores the factor U^p in the displayed CPH9; CPH11 and its proof already used that factor. The exact first candidate is preserved under versions/current_conditional_power_height_forecast_bound_11e96bd0.md.
The unrestricted Hölder target remains open.

The theorem below uses the actual augmented particle law of HSP35 v2,
`fe42198eb3ab21c7ab8715666a791b6ec58385e8`, with its scoped root audit
at `research/2026-11-20-duality-contact/audits/root_audit_singular_height_superposition_and_optional_trace_v2.md`. The full source and full audit were read.
Its physical row may depend on the entire augmented predictable history.
No prescribed rough row is replaced, and no conditional contact-kernel
realization is asserted. The positive height is the actual finite HSP height.

The full stable forecast comparison BSR35,
`original_full_stable_bounded_square_forecast_renewal.md`, supplies the
separate noisy-position velocity nonconcentration used in Section 5. Its
same argument works for the heavier Student tail chosen here. The new
estimate is a conditional POSITIVE power of the actual height, on the same
unweighted observation carrier, uniform in the observed position. It is not
an exponential-height weighting or a new spatial density theorem.

## 1. Exact assumptions and statement

Fix `d>=1`, `0<sigma<2`, and `0<lambda<=Lambda`. On a buffered finite
physical strip let `(X_t,V_t,r_t)` be an actual HSP augmented law. Write

    H_t=r_t/(1-r_t),             H_R=R H/(R+H), R>=1.

The physical coordinates obey `dX=V dt`, have no continuous velocity
martingale, zero drift under the symmetric physical truncation, and full
predictable physical mark marginal

    k_t(w)|w|^(-d-sigma)dw dt,
    lambda<=k_t(w)=k_t(-w)<=Lambda.                       (CPH1)

At every ordinary admissible source/control, the complete augmented
generator `A_u` satisfies `A_u H_R<=A`, where `A>=0` is structural for
the declared construction. Its only extra diffusion is vertical. The
physical/height jump measure retains every actual receiving height.
At every singular source/control,

    B_u(physical test)=0,       B_u H_R<=0.             (CPH2)

The singular activity can have its own state argument; it need not be
carried by the current particle. All these statements are exactly HSP's
closed control constraints, not consequences of the physical marginal alone.

Fix

    0<p<sigma/(d+sigma),
    q=1/(1-p),
    d<m<=(1-p)(d+sigma).                              (CPH3)

There is such an `m` precisely because of the strict bound on `p`.
Let

    K_e(z)=c_m e^(-d)(1+|z/e|^2)^(-m/2),

where `c_m` normalizes the mass to one. For deterministic buffered times
`s<t`, write `Delta=t-s`, and assume

    Delta^(1+sigma)/e^sigma<=L<infinity.               (CPH4)

Let `Y=X_t+e Z_m`, where `Z_m` is independent of the whole augmented
law and has density `K_1`. Then, for almost every realized past and every
output in a continuous version of the conditional kernels,

    E[(1+H_t)^p | F_s,Y=y]
       <= C[(1+H_s)^p+A Delta].                       (CPH5)

The constant depends only on `d,sigma,Lambda,p,m,L`; the lower row is
not used in CPH5. In particular `e=Delta^(1+1/sigma)` gives a fixed
structural constant. No moment of velocity, density of the physical law,
or deterministic representation `H=H(t,x,v)` is assumed.

The statement is for the actual complete law on the declared strip.
If a process is stopped on a finite source domain, its true boundary
terms remain in the argument; they cannot simply be omitted to claim CPH5.

## 2. A full-tail relative Student-kernel estimate

For `b` satisfying `d<b<=d+sigma`, set

    W_b(z)=(1+|z|^2)^(-b/2).

For every even row `0<=k<=Lambda`,

    |L_k W_b(z)|<=C W_b(z).                            (CPH6)

Here `L_k` is the paired full stable velocity operator. A direct proof
avoids any regularity of the row. On `|z|<=2`, bounded second derivatives
pay marks of size at most one, bounded values pay the remaining integrable
tail, and `W_b` has a fixed positive lower bound. On `|z|>2`, split into
`|w|<|z|/2` and its complement. Along the small-mark segment,

    |D^2 W_b(z+theta w)|<=C |z|^(-b-2).

The paired second increment therefore integrates to at most
`C |z|^(-b-sigma)`. In the complementary sending loss the same bound
holds. For the receiver term, split further into `|z+w|<=|z|/2`
and its complement. The first piece is bounded by

    C |z|^(-d-sigma) integral W_b(u)du,

which is at most `C |z|^(-b)` because `b>d` makes the integral finite
and `b<=d+sigma`. On the other piece `W_b(z+w)<=C |z|^(-b)` and the
remaining mark mass is `O(|z|^(-sigma))`. This proves CPH6.

For a frozen final output `y` and intermediate time `a in [s,t]`, put

    K(a,x,v)=K_e(y-x-(t-a)v),       tau=t-a.

Its material derivative vanishes exactly. Changing physical mark `w`
to `tau w/e` in the paired operator gives

    |L_k K|<=C (tau/e)^sigma K,
    |L_k K^q|<=C (tau/e)^sigma K^q.                   (CPH7)

The exponent of `K^q` is `m q`, which lies in `(d,d+sigma]` by CPH3.
All original marks are integrated, including marks that move the forecast
from a distant tail point into the center of the observer. This is the
reason for retaining the condition `m q<=d+sigma`.

## 3. Exact concave-power product inequality

First work with the bounded coordinate `H_R` and write `U=1+H_R>=1`.
For a physical/height jump let

    a=K_receiver/K_source>0,       y=U_receiver/U_source>0.

The scalar Young inequality, with `q=1/(1-p)`, is

    a y^p-p y+p-1 <= (1-p)(a^q-1).                   (CPH8)

Indeed the maximum over `y>=0` is attained at `y=a^q`; the actual
nonnegative receiving height is a subset of this permitted range.
Consequently the complete ordinary generator satisfies

    (partial_t+A_u)[K U^p]
       <= p A K U^(p-1) + U^p (partial_t+v.grad_x)K
                    +(1-p) U^p K^(1-q) L_k(K^q).     (CPH9)

To check the compensation: subtract `p K U^(p-1) A_u H_R` from the
joint jump generator. Its nonlinear remainder is exactly

    K U^p [a y^p-1-p(y-1)]
                       -U^p chi_0(w)w.grad_v K.

The right side of CPH8 produces the paired operator in CPH9 because
`(1-p)q=1`. Thus the physical linear compensator matches exactly;
increment evenness permits its symmetric convention. No receiving
height or mixed jump term is discarded. Pure vertical jumps correspond
to `a=1` and give a nonpositive remainder. The vertical diffusion term
has sign `p(p-1)<=0` and is nonpositive as well. There is no physical
or mixed continuous diffusion in HSP's admitted control closure.

For a singular control, the physical phase does not move. Concavity gives

    B_u(K U^p)=K B_u(U^p)
                  <=p K U^(p-1) B_u H_R<=0.          (CPH10)

This holds at the singular measure's own state argument, so it does not
require that measure to be supported on the current particle state.

For the forecast kernel, CPH7 and `U^(p-1)<=1` now give

    (partial_t+A_u)[K U^p]
       <=p A K+C ((t-a)/e)^sigma K U^p,              (CPH11)

with a nonpositive singular contribution.

At each fixed `R`, the test and its height derivatives are bounded.
The transported cutoffs used in HSP/HAT extend its compact core to this
forecast test: the material derivative cancels before localization,
the physical generator and square are bounded at fixed `e,t`, and the
mixed cutoff term tends to zero against the finite height activity.
Thus CPH11 is a genuine conditional martingale inequality on the same
augmented law, not a formal PDE for a limiting height field.

## 4. Conditional propagation and posterior normalization

Define, conditionally on `F_s`,

    m_a(y)=E[K_e(y-X_a-(t-a)V_a)|F_s],
    n_(a,R)(y)=E[K_e(y-X_a-(t-a)V_a)(1+H_R(a))^p|F_s].

CPH7 applied to the unchanged physical law gives

    exp(-C L) K_s(y)<=m_a(y)<=exp(C L) K_s(y),
    K_s(y)=K_e(y-X_s-Delta V_s)>0,                   (CPH12)

because

    integral_s^t ((t-a)/e)^sigma da
                 =Delta^(1+sigma)/[(1+sigma)e^sigma]<=L/(1+sigma).

Integrating CPH11 with its deterministic integrating factor, retaining
the nonpositive singular measure, yields

    n_(t,R)(y)
       <=C K_s(y)[(1+H_R(s))^p+A Delta].             (CPH13)

This uses only the conditional martingale equation and conditional
Gronwall; no Markov property is imposed. Uniform localization followed
by conditional Fatou is legitimate for the upper bound. At fixed `R`
the core terms are integrable by HSP's actual activity domination.

Let `R` increase to infinity. Monotone conditional convergence applies
to the nonnegative powers and gives CPH13 with the finite actual height
`H`. The right side is finite on every realized past where `H_s<infinity`.
Dividing by the actual conditional density `m_t(y)` in CPH12 proves CPH5.

For simultaneous output versions, prove the martingale identities on
a countable dense set of `y` first. The Student logarithmic derivative
bound `|grad K_e|<=C e^(-1)K_e` and the same bounds on compact output
neighborhoods give conditional dominated continuity of numerator and
denominator. This extends the inequality to every output for those
versions. A merely almost-every-output formulation also suffices.

## 5. A bounded-height part carries the fresh directional dispersion

Set `epsilon=Delta^(1/sigma)` and `e=Delta epsilon`. The BSR proof,
with this Student exponent `m`, gives structural `a_0,p_0>0` such that
for every past-known unit direction `l` and velocity center `z`,

    P(|l.(V_t-z)|>=a_0 epsilon | F_s,Y=y)>=p_0.       (CPH14)

The BSR relative-Hessian proof uses only Student logarithmic derivative
bounds, a bounded positive annular ratio at `tau |w|/e<=2`, and the
full relative operator estimate for `K`. Those remain valid for
`d<m<=d+sigma`; its bounded probe and all original tails are unchanged.
As in BSR, simultaneous parameters allow centers and directions chosen
from the past and frozen output, without conditioning on future path data.

Let `B_s=(1+H_s)^p+A Delta` and choose

    M_s=[2 C B_s/p_0]^(1/p).

CPH5 and conditional Markov give

    P(1+H_t>M_s | F_s,Y=y)<=p_0/2.

Combining with CPH14 on the SAME law and observer yields

    P(|l.(V_t-z)|>=a_0 epsilon, 1+H_t<=M_s
                                      | F_s,Y=y)>=p_0/2. (CPH15)

For bounded past height and bounded `A Delta`, the retained height is
structural. No subtraction of signed rate measures or selection after
changing the law is involved.

## 6. Exact gain, restrictions, and next test

CPH5 controls an actual positive height moment after conditioning on the
noisy spatial endpoint and the whole past. A global optional first-moment
bound alone would not justify such a normalized, output-uniform statement.
Its proof pays the entire physical/height cross-jump term by concavity
and uses a compatible heavy observation tail. CPH15 then keeps the BSR
velocity dispersion inside a bounded-own-height piece of the same cohort.

The velocity separation is still of order `e^(1/(1+sigma))`. This is not
an exact-position conditional covariance floor, not a jump-to-occupation
trace for MSR/BTT's unrelated Borel normal, and not a positive overlap of
the two native colors. For the log-height restarted RHB law, `H` here is
that law's actual log-height; translating CPH15 to original own height
retains the exponential conversion in RHB16. It must not be replaced by
a structural bound for the original height without that price.

The next executable test is to insert CPH15 into the paid native
receiver/current comparison on the SAME natural-scale observation,
retaining its vanishing velocity scale. In particular, a proof would
still need to convert this bounded-height noisy spread into a receiving
or transport action that defeats native color segregation. This note
does not assert that conversion.
