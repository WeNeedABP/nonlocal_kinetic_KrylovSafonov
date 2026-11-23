# CDR36 — A conditional receiving-height reservoir on the same fresh source

21 November 2026. Author: `/root/contact_current`.
**Candidate actual-law auxiliary theorem; independent audit requested.**
The unrestricted target remains open.

CPH36 bounds a descendant's own height after a noisy position observation.
The estimate below bounds the ORIGINAL auxiliary height at actual selected
RECEIVERS, under a source observation that preserves their common unweighted
receiving-velocity law. A retained part of the concavity debit is essential.
The source channel is at the natural kinetic scale, and its sending rate
has an extra velocity decay that pays the full forecast-kernel ratio.

The theorem is about all selected births, with their actual Campbell
multiplicity. It does not claim that the same product holds at a later
descendant time, or that far Student outputs localize the physical source.

## 1. Exact law, scale, observer, and statement

Use the actual HSP35 v2 augmented law
`fe42198eb3ab21c7ab8715666a791b6ec58385e8`, with its root audit
`4b7feb677d0406be381122d05ae460d3480e22d3`. Its nonnegative finite
cadlag height H has the honest supermartingale bounds, and the physical
coordinates have the full predictable increment-even stable row

    dX=V dt,
    k_t(w)|w|^(-d-sigma)dw dt,       lambda<=k_t(w)<=Lambda.

There is no continuous physical velocity martingale and no extra physical
singular action. All equations are legal on the declared complete strip.
The bounded actual caps `H_R=R H/(R+H)` satisfy `H_R-A t` supermartingale,
with `A>=0`. Native own-height conclusions, when invoked, retain HSP's
separate all-time lower-trace hypothesis. No common-noise conditional
contact-kernel realization is asserted.

Read inputs: CPH36 v2 `f000adfbd3344cefdd5206f777c8e76c522dc803`
and its independent audit `46a69e1f7a748cc42e117424c1affee657cc3dbb`;
BRR36 `ccdb94ff0fec0979e51eb7a9b05972db879b187a` and its independent
audit `a8b6d886e2d317a744e27f431bd7a1772331534a`. The two new estimates
below are proved directly rather than inferred from those audits.

Choose the CPH parameters

    0<p<sigma/(d+sigma),
    q=1/(1-p),          d<m<=(1-p)(d+sigma),
    beta=1-p,
    K_e(x)=c_m e^(-d)(1+|x/e|^2)^(-m/2).             (R1)

Fix deterministic buffered times `s<t`, with

    Delta=t-s=epsilon^sigma,       e=Delta epsilon.

The center z is known at time s; it may be a fixed vector or an
`F_s`-measurable vector, fixed throughout this experiment. Fix a bounded
probability density rho supported in `B_(R_0)`, and put

    rho_(epsilon,z)(u)=epsilon^(-d)rho((u-z)/epsilon),
    M_v=d+sigma+m,
    j_(epsilon,z)(v)
       =c_0 epsilon^(-sigma)<(v-z)/epsilon>^(-M_v),
    U=1+H,       w_p(H)=U^(-beta).                  (R2)

Choose the structural `c_0>0` small enough that `j rho_(epsilon,z)`
is a subkernel of the original physical jump measure. Mark that channel
with the additional predictable SENDER factor `w_p(H_pre)`. No original
jump or subsequent path is changed. Its selected rate is at most
`c_0 epsilon^(-sigma)`, so the selected count has finite expectation
on the length-Delta strip.

At every selected birth tau in `(s,t]`, record its actual receiving
height H_tau and receiving velocity u=V_tau. Give that record the source
observation

    O=X_tau+(t-tau)z+e Z_m,                         (R3)

where `Z_m` is independent of the original law and marks and has density
K_1. This is a finite Campbell observation measure; it is not the actual
terminal position. Birth time and position determine the noiseless
center in R3, which does NOT depend on the receiving velocity u.

For a fixed output y define its conditional unnormalized birth mass and
receiving first-height density by

    B_s(y)=E[sum_selected K_e(y-X_tau-(t-tau)z)|F_s],
    Q_s(y)=E[sum_selected H_tau K_e(y-X_tau-(t-tau)z)|F_s]. (R4)

Write

    K_s^*(y)=K_e(y-X_s-Delta V_s),
    J_s=<(V_s-z)/epsilon>^(-(d+sigma+2m)).

Then the claimed bounds are

    B_s(y)>=c exp(-beta A Delta) K_s^*(y) U_s^(-beta) J_s,
    B_s(y)<=C K_s^*(y),
    Q_s(y)<=C K_s^*(y)[U_s^p+A Delta].              (R5)

Constants depend only on the displayed structural parameters and rho.
They are independent of epsilon, y, the actual predictable row, and any
velocity moment. A fixed `A Delta` factor is displayed rather than
discarded. Consequently the ACTUAL receiving mean under this birth
observation obeys

    Q_s(y)/B_s(y)
       <=C exp(beta A Delta) J_s^(-1)
                       [U_s+A Delta U_s^beta].     (R6)

If `|V_s-z|<=B epsilon` and `H_s<=M_0`, R6 is uniform in every output y
with a constant depending only on B, M_0 and `A Delta`. The exact
UNWEIGHTED receiving density remains `rho_(epsilon,z)` after the source
observation; the receiving height may still correlate with that velocity.

The first inequality in R5 holds also at the level of the birth-time
mass density, with an additional factor `epsilon^(-sigma)`. The receiving
height upper bound is integrated in birth time. Section 5 states precisely
the resulting almost-every-age conclusion, without making it pointwise.

## 2. Retaining half of the actual power concavity debit

For r>0 define

    d_p(r)=1+p(r-1)-r^p>=0,
    B_q(a)=a^q-1-q(a-1)>=0.

There is a finite constant `C_p` such that for every a,r>0,

    a r^p-1-p(r-1)
       <=-d_p(r)/2+(a-1)+C_p B_q(a).               (R7)

To prove it, add `d_p(r)/2` to the left side and maximize over r.
The maximum is

    F_p(a)=(1-p)[(2a-1)_+^q-1]/2.

This includes the case a<=1/2, where the supremum is approached at
r=0. The convex function F_p satisfies `F_p(1)=0`, `F_p'(1)=1`.
The ratio `[F_p(a)-(a-1)]/B_q(a)` extends continuously at a=1,
has finite limits at zero and infinity, and is bounded on every
remaining compact interval. This proves R7. The extra term has the
exact linear normalization needed for the physical compensation.

At a genuine height jump, put

    D_p(h,h')=(1+h)^p+p(1+h)^(p-1)(h'-h)-(1+h')^p. (R8)

Thus `D_p=U^p d_p(U'/U)`. This is the concavity debit of `U^p`,
not the debit divided by p used for the alternative reservoir `phi_p`.

For fixed terminal y set the actual material forecast

    K_a=K_e(y-X_a-(t-a)V_a),         s<=a<=t.         (R9)

Its material derivative vanishes before any estimate. At a joint
physical-height jump use `a_K=K_post/K_pre` in R7. In the product
semimartingale formula for `K U^p`, subtracting `U_pre^p dK` leaves
exactly

    K_pre U_pre^p[a_K r^p-a_K-p(r-1)]
       <=-K_pre D_p/2+C_p K_pre U_pre^p B_q(a_K).  (R10)

Pure height jumps have `a_K=1` and only the favorable debit. A
continuous height martingale contributes a nonpositive concavity term;
it has no continuous physical martingale with which to make a mixed
quadratic term. The decreasing part of the actual height supermartingale
has the favorable sign. Thus no assumption that HSP's separate singular
control state lies on the path is needed: this is ACTUAL semimartingale
calculus after HSP has supplied the height process.

Prove the calculation first with the bounded actual height cap H_R.
Its supermartingale drift is at most A. Physical forecast tests extend
from the HSP core by its transported cutoff argument. At fixed R every
term is locally integrable, and the full physical compensation in the
last term of R10 is

    integral B_q(K_post/K_pre) k nu
       =K_pre^(-q)L_k(K^q)-q K_pre^(-1)L_k K.       (R11)

The CPH full-tail estimates give

    |L_k K|<=C ((t-a)/e)^sigma K,
    |L_k K^q|<=C ((t-a)/e)^sigma K^q.

They apply because both exponents m and mq lie in `(d,d+sigma]`.
Their time integral is bounded at the scale R1--2. The same conditional
product comparison as CPH gives, uniformly over a and R,

    E[K_a(1+H_R(a))^p|F_s]
                     <=C K_s^*(y)[U_s^p+A Delta].

Retain the debit in R10 instead of dropping it, localize before taking
expectations, and discard only the nonnegative terminal product. Then
increase R. The actual jump debits in R8 converge pointwise and are
nonnegative, so conditional Fatou applies even though they need not
increase monotonically in R. The result is

    E[sum_(s<a<=t) K_(a-) D_p(H_(a-),H_a)|F_s]
                     <=C K_s^*(y)[U_s^p+A Delta].   (R12)

Every actual height jump is included. Neither an integrable maximal H
nor a finite unconditioned entrance mean is assumed. One may first
test the conditional statement on `F_s` events where H_s is bounded.

## 3. The source decay pays the RECEIVING forecast factor

Let u be in the support of `rho_(epsilon,z)` and v a sending velocity.
The source-channel acceptance probability, before the height factor, is

    p_0(v,u)=j_(epsilon,z)(v)rho_(epsilon,z)(u)
                           /[k(u-v)|u-v|^(-d-sigma)].

Since `|u-v|<=C epsilon <(v-z)/epsilon>`, R2 gives

    0<=p_0<=1,
    p_0(v,u)<=C <(v-z)/epsilon>^(-m).               (R13)

The Student ratio inequality and `(t-a)/e<=1/epsilon` imply

    K_a(x,u)/K_a(x,v)
                     <=C <(v-z)/epsilon>^m.        (R14)

Consequently `p_0 K_post/K_pre<=C`, uniformly in output y and in
all sending velocities. The extra m in the sending exponent M_v
is what pays this ratio; the minimally decaying source alone would
not give R14's cancellation.

BRR's elementary power-reservoir inequality, with the R8 normalization,
reads

    U^(-beta) h'
          <=[4/(p(1-p))]D_p(h,h')+4U^p.            (R15)

Multiply by `p_0 K_post`, condition on the original path and sum physical
jumps. R13--14 bound its debit term by R12. For the remaining count use
the exact physical compensator and

    j_(epsilon,z)(v) integral rho_(epsilon,z)(u)K_a(x,u)du
                      <=C epsilon^(-sigma) K_a(x,v). (R16)

Conditional CPH bounds and `Delta epsilon^(-sigma)=1` then give

    E[sum_selected H_tau K_tau(post)|F_s]
                      <=C K_s^*(y)[U_s^p+A Delta]. (R17)

There is no receiving-height weight in the marking probability. The
receiving height in R17 is the actual finite H_tau, including any actual
vertical effect at that time. No prelimit receiving mark is identified.

At a selected receiver, `|V_tau-z|<=R_0 epsilon`. Hence

    K_e(y-X_tau-(t-tau)z) is comparable with K_tau(post), (R18)

with structural constants for every y. This proves the Q upper bound
in R5 and preserves the observer R3's independence from receiving u.
Replacing R3 by actual terminal position would require a different
observer statement; the unweighted rho factor could then be lost.

## 4. Positive mass under the SAME source output

By the exact selected compensator, the birth-time/output mass density is

    b_a(y)=E[j_(epsilon,z)(V_a)U_a^(-beta)
                 K_e(y-X_a-(t-a)z)|F_s].           (R19)

Cadlag and predictable left limits agree for this ordinary-time integral.
Comparison with K_a gives

    c epsilon^(-sigma) K_a J(V_a)U_a^(-beta)
       <=j_(epsilon,z)(V_a)U_a^(-beta)K_a^z
       <=C epsilon^(-sigma) K_a,

    J(v)=<(v-z)/epsilon>^(-(d+sigma+2m)).             (R20)

The mass comparison `E[K_a|F_s]<=C K_s^*` proves the upper bound.
For the lower bound apply BRR's inverse-power product calculation to
the physical test `F_a=K_a J(V_a)` and `g=U^(-beta)`.

Its material derivative is zero. Its logarithmic first and second
velocity derivatives have the scale bounds `C/epsilon` and
`C/epsilon^2`. For a physical increment w its negative log ratio is
at most `C log(1+|w|/epsilon)` (with a harmless constant inside the
logarithm). The same paired-small-mark/negative-large-mark proof as
BRR B10 therefore gives, with `q_b=1/(beta+1)`,

    L_k(F_a^q_b)>=-C q_b epsilon^(-sigma)F_a^q_b.   (R21)

Only a LOWER estimate is needed; the product's tail exponents need
not be integrable in velocity. Its complete lower product comparison is

    (partial_a+A_actual)(F_a U^(-beta))
           >=-[beta A+C epsilon^(-sigma)]F_a U^(-beta), (R22)

with favorable convex vertical jump and diffusion terms. The same
conclusion follows directly from the bounded-cap actual semimartingale
formula and inverse-power Young inequality. The bounded cap limit is
paid by bounded convergence, as in the independent BRR audit.

Thus for every a in the interval, in the conditional version,

    E[K_a J(V_a)U_a^(-beta)|F_s]
       >=c exp(-beta A Delta)K_s^*(y)J_s U_s^(-beta). (R23)

Equations R19--23 give the claimed birth-time mass floor

    b_a(y)>=c epsilon^(-sigma)exp(-beta A Delta)
                              K_s^*(y)J_s U_s^(-beta). (R24)

Integrating in a proves the lower bound in R5. Division by this
ACTUAL source output denominator gives R6. Countable output sets and
the Student local relative derivative bound give simultaneous continuous
output versions, using the same conditional dominated-continuity argument
as the CPH audit. No unrelated reference density is used as a denominator.

## 5. Exact product and the time-integrated meaning of the bound

Conditional on the initial past, the source birth law before observation
has the exact form

    xi(da,dx,dI) rho_(epsilon,z)(u)du.

Multiplying by R3's observation density leaves

    K_e(y-x-(t-a)z) xi(da,dx,dI) rho_(epsilon,z)(u)du. (R25)

The unweighted receiving factor is therefore identical for both colors
whenever the chosen z and epsilon are identical. The original latent
history remains in the law; it is not automatically part of the source
observation when two colors are mixed. Receiving heights remain hidden
marks with the first-moment estimate proved above.

Disintegrate Q in birth time and write its density as `q_a(y)`;
its finite integral follows from R5. At almost every age let
`M_a(y)=q_a(y)/b_a(y)`, the ACTUAL receiver height mean conditional
on that birth time and source output. R24 yields

    (1/Delta) integral_s^t M_a(y)da
       <=C exp(beta A Delta)J_s^(-1)
                              [U_s+A Delta U_s^beta]. (R26)

Thus for each fixed output, a large proportion of ages have a bounded
conditional receiving first moment. For two laws with the same z and
epsilon and common bounded entrance budgets, Markov's inequality with
a sufficiently large fixed threshold gives a common positive-measure
set of good ages. R26 does NOT assert a bound at every single age.

## 6. What this closes and what it does not

The receiving first-height moment is now controlled on the SAME noisy
source carrier and with the SAME unweighted receiving velocity law. This
is stronger than applying CPH only to a descendant's own height or using
an unconditioned BRR sum. It preserves every full physical mark, actual
height jump and source age.

The natural parameters are retained: velocity scale epsilon, time scale
`epsilon^sigma`, position observation scale `epsilon^(1+sigma)`.
The receiving center must be the same when comparing colors; R6 retains
the explicit penalty if its sending velocity is far from that center.

Most importantly, a Student output far from the physical source can be
generated by a large observation error. Uniformity in y of the height
bound does not make that error small. Any use of common-receiver native
separation must still pay the ACTUAL conditional noise displacement,
calendar-time alignment, and source-mass weights. No exact-position
density, fixed-scale conditional covariance, or spatial communication
theorem is inferred here.
