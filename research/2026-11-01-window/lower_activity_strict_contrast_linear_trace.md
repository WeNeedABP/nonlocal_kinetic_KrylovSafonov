# A wider strict-contrast class has linear traces and BV ranks

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: complete candidate extending PPT/GPC to the buffered linear
endpoint; independent audit requested. It does not close the source
trace gate or the unrestricted Holder problem.

## SCL1. Exact row condition and conclusion

Fix 0<sigma<1 and 0<lambda<=Lambda. Use the finite positive constants
from `lower_activity_pucci_power_threshold.md` (PPT):

    P_sigma=integral_(sqrt(2))^infinity
                    log(w^2-1) w^(-1-sigma)dw,
    N_sigma=-integral_0^(sqrt(2))
                    log|1-w^2| w^(-1-sigma)dw.

Assume the STRICT inequality

    lambda P_sigma-Lambda N_sigma>0,
    equivalently Lambda/lambda<R_sigma=P_sigma/N_sigma. (SCL1)

Every actual predictable even scalar row between
lambda|w|^(-1-sigma) and Lambda|w|^(-1-sigma), with arbitrary
history/state/mark dependence, then has BLT's buffered linear pair
tube, finite expected transverse crossing count, and actual rank
BV conclusion. LPC's logarithmic near-origin hitting bound and
finite total crossing count also hold. The same statements hold if
these two bounds are imposed only on small marks and an arbitrary
even stable upper bound is imposed on the remaining marks.

These are ordinary buffered-source conclusions from bounded initial
phase, with constants depending on the strict margin in SCL1. The
conditional p=1 bound from a joint-origin source remains false.
The equality Lambda/lambda=R_sigma is NOT included here, even though
PPT gives every positive power q there.

## SCL2. Uniform small-q scalar positivity

Let e_q(y)=|y|^q and o_q(y)=sgn(y)|y|^q. PPT proves

    A(q)/q -> a_*=lambda P_sigma-Lambda N_sigma>0.

Choose q_0<sigma/2 small enough that A(q)>=a_* q/2 for
0<q<=q_0. For every admitted row K and y!=0, scaling its symmetric
second differences gives

    L_K e_q(y)>=A(q)|y|^(q-sigma)
                  >=(a_*/2)q |y|^(q-sigma).        (SCL2)

There are also UNIFORM absolute bounds

    integral |delta_w^2 e_q(y)| |w|^(-1-sigma)dw
                                  <=C q |y|^(q-sigma),
    integral |delta_w^2 o_q(y)| |w|^(-1-sigma)dw
                                  <=C |y|^(q-sigma). (SCL3)

For the even profile, divide the second difference at y=1 by q and
use precisely PPT2's domination: O(w^2) near zero, an integrable
logarithm near w=1, and O(w^q_0 log(2+w)) at infinity. The corresponding
integral stays bounded. For the odd profile no division by q is
needed: at y=1 its second difference is O(w^2) near zero uniformly
in q, bounded near w=1, and bounded by C(1+w^q_0) at infinity.
Scaling proves SCL3. Values at y=0 are irrelevant for the positive
convolution below; its singular majorant has exponent q-sigma>-1.

## SCL3. Stable smoothing retains the even factor q

Put kappa=1+sigma and let P_t be the positive symmetric kappa-stable
test semigroup with multiplier exp(-t|xi|^kappa). Set

    t_D=a^kappa+b|D|, r=t_D^(1/kappa), S=|Y|+r,
    E_(q,a)(D,Y)=P_(t_D)e_q(Y),
    O_(q,a)(D,Y)=sgn(D)P_(t_D)o_q(Y),              (SCL4)

with a>0 initially. As in GPC5, the unit stable density is bounded,
positive, and O(|z|^(-2)); in particular it has all moments below
one, which suffices here since q'<sigma<1. Since
q-sigma stays in the compact interval [-sigma,-sigma/2] subset
(-1,0), the negative-power convolution estimates are uniform in q:

    P_t |.|^(q-sigma)(Y) is comparable to S^(q-sigma). (SCL5)

Hold the actual row K fixed under this POSITIVE test convolution.
Absolute Fubini is paid by SCL3 and q-sigma>-1. Consequently

    L_K E_(q,a)>=c q S^(q-sigma),
    |L_K O_(q,a)|<=C S^(q-sigma).                  (SCL6)

The time derivatives have the sharper bounds

    |partial_t P_t e_q(Y)|<=C q S^(q-kappa),
    |partial_t P_t o_q(Y)|<=C S^(q-kappa).          (SCL7)

Indeed the cosine power coefficient c_q satisfies c_q/q->1, while
the odd sine coefficient tends to 2/pi. Differentiation after stable
smoothing leaves the oscillatory amplitude
exp(-xi^kappa)xi^(kappa-q-1). Here kappa-q lies in a compact subinterval
of (1,2) after reducing q_0. Splitting at 1/|Y| and integrating twice
by parts, as in GPC5, gives the decay uniformly in q. The cosine
coefficient supplies the extra q in the first line of SCL7.

Therefore the regular transport terms satisfy

    |Y partial_D E_(q,a)|<=Cb q S^(q-sigma),
    |Y partial_D O_(q,a)|<=Cb S^(q-sigma).          (SCL8)

Choose ONE b>0 small enough to absorb the even transport in SCL6,
independently of q. Then choose ONE M_*>0 large enough that

    U_(q,a)=(M_*/q)E_(q,a)+O_(q,a)>=0

has nonnegative regular generator/transport part for every q<=q_0
and every admitted actual row. Its positive interface source is

    2delta_0(D) Y P_(a^kappa)o_q(Y),               (SCL9)

which tends to 2delta_0(D)|Y|^(1+q) as a->0. This is the exact
uniform multiplier M_q=M_*/q needed by BLT; merely knowing A(q)>0
for each q would not have supplied it.

## SCL4. Renormalized stable logarithms and the cutoff payment

Let Z be a unit symmetric kappa-stable random variable. Then the
even profile in SCL4 is B_q=E|Y+rZ|^q. Subtract the SAME constant
M_*/q from the whole potential. Uniformly for q<=q_0<q'/2 and a<=1,
with one fixed q'<sigma,

    (B_q-1)/q>=E log|Y+rZ|
                      >=log(|Y|+r)-C,
    [(B_q-1)/q]_++|O_(q,a)|
                      <=C[1+|Y|^q'+r^q'].          (SCL10)

Here E log|y+Z|=log(1+|y|)+O(1). To check the logarithm without
an unproved kernel premise, its negative part is uniformly bounded
by the bounded density times the integral of -log|u| on |u|<1.
Its upper bound follows from E log(1+|Z|)<infinity. For large |y|,
the event |Z|<=|y|/2 supplies log|y|-C; the discarded probability is
O(1/|y|) by the O(|z|^-2) density tail, so its loss times log|y|
is bounded. This proves the lower bound as well. Positive powers
are paid by the fixed q'<kappa stable moment.

Since r>=(b|D|)^(1/kappa), SCL10 gives exactly BLT's uniform
renormalized positive and negative endpoint bounds, with only
log^-(|D|) on the negative side. Buffered spatial PTC pays this
logarithm, also after D mollifier shifts.

For the small-mark version extend the row outside its cutoff by
any fixed row within [lambda,Lambda]. The resulting whole row
still satisfies SCL2--8. Second differences of the renormalized
potential obey, uniformly in q and a<=1,

    |delta_w^2 U_(q,a)(D,Y)|
      <=C[1+|Y|^q'+|w|^q'+|D|^(q'/kappa)
                                      +log^-(|D|)]. (SCL11)

Thus every finite signed error measure with a finite q' moment is
paid in expected ordinary buffered occupation. In particular the
large-mark row difference is paid. No q-dependent loss remains.

## SCL5. The linear trace, rank and polarity passages

Convolve the whole U_(q,a) in D by the same one-sided eta_delta.
At a>0 it is already smooth in Y, so GPC's stopped actual-row Ito
formula applies directly. The endpoint subtraction in SCL10 and
the averaged error in SCL11 are uniform in q,a,delta<=1. Let a->0
at fixed q,delta. The source in SCL9 is nonnegative and converges
pointwise, so Fatou gives

    E integral_s^T eta_delta(D_t)|Y_t|^(1+q)dt<=C

with C independent of small q and delta. Now q->0 gives the
buffered linear tube by Fatou. BLT's outgoing-visit argument and
its independent-copy Fubini proof give finite expected transverse
crossing count and actual rank BV, without a first velocity moment.

The optional stopping proof of LPC applies too. In that proof choose
a<=epsilon and (b delta)^(1/kappa)<=epsilon. At a hit of
|Y|+(b|D|)^(1/kappa)<=epsilon, the smoothed even profile is bounded
by epsilon^q E[C(1+|Z|)]^q<=epsilon^q exp(Cq), uniformly for small q;
the logarithmic moment generating function is finite because
q_0<q'<kappa. Taking q=1/log(1/epsilon) makes the renormalized
endpoint at most -c log(1/epsilon)+C. The same PTC/moment payment
therefore proves the logarithmic hitting bound. Ordinary predictable
compensation excludes velocity jumps at D=0, so LPC's no-tangency
and finite-total-crossing conclusion follows unchanged.

## SCL6. Dimension and contrast consequences, and exact exclusions

For a d-dimensional even row between lambda|w|^(-d-sigma) and
Lambda|w|^(-d-sigma), any fixed one-dimensional projection has
the SAME contrast ratio: the common perpendicular radial integral
multiplies both bounds. Thus PLT's actual projection argument gives
SCL's projected linear traces, BV ranks and finite projected meetings
in every dimension under SCL1. A small full-mark cutoff again creates
only the finite projected error paid by SCL11, even when the projected
increments are tiny.

PPT proves R_sigma is asymptotic to 16/(pi^2 sigma^2) as sigma->0.
Hence every fixed finite ellipticity contrast satisfies SCL1 for
all sufficiently small positive sigma. This is a substantive trace
endpoint result for that class of unrestricted measurable rows; it
is not a Holder theorem for that class.

At equality Lambda/lambda=R_sigma, the zero-power coefficient vanishes.
PPT still gives A(q)>0 for every q>0, but the uniform lower bound
A(q)>=c q used here is absent. Therefore neither the M_*/q choice
nor the buffered linear endpoint follows from this proof at equality.
The arbitrary-contrast regime at a fixed larger sigma, and the
ordinary-occupation to rank-trace representative issue, remain open.

## SCL7. The strict margin also pays the critical joint potential

Choose M_* in SCL3 with unused positive slack. Equations SCL6--8
then retain c S^(q-sigma) in the regular generator, in addition to
the nonnegative crossing source. Keep this term through the same
D convolution, optional localization and renormalized endpoint
calculation. All expected errors remain uniformly bounded in q,a
by SCL10--11.

Nonnegative Fatou first removes the D smoothing and a, and then lets
q->0. It proves the buffered ordinary-source bound

    E integral_s^T
      (|V_t-V'_t|+(b|X_t-X'_t-z|)^(1/(1+sigma)))^(-sigma)dt
                                                    <=C. (SCL12)

This is the critical q=0 version of the earlier GPC joint negative
power potential. The projected all-dimensional version follows by
PLT exactly as before. It is not the pure spatial negative power
from shifted AAP/LPC6; no such stronger bound is claimed for this
centered strict-contrast construction. Finite critical joint energy
alone does not settle the ordinary-source to crossing-trace support
question.

## SCL8. The strict logarithmic margin also allows a negative power

The strict class SCL1 has a buffered crossing exponent BELOW one.
This extension uses a different normalized coefficient on q<0; it
must not reuse PPT's positive-power Pucci expression with the wrong
sign. For -eta<=q<0 define

    Atilde(q)=integral_0^infinity
        [lambda (d_q(w)/q)_+-Lambda (d_q(w)/q)_-]
                                            w^(-1-sigma)dw.

The same power-log domination as PPT2, now with an integrable
|1-w|^(-eta)|log|1-w|| majorant near w=1, proves

    Atilde(q)->lambda P_sigma-Lambda N_sigma=a_*>0.

For every admitted row and y!=0, this gives the CORRECT lower bound

    L_K(e_q/q)(y)>=Atilde(q)|y|^(q-sigma)
                              >=c |y|^(q-sigma).   (SCL13)

Equivalently, since q is negative, taking the lower row bound for
L_K e_q itself and then dividing by q would reverse the inequality
and would be invalid here.

Choose eta<min(sigma,1-sigma). The unregularized normalized even
absolute curvature and odd absolute curvature are bounded by
C|y|^(q-sigma), uniformly for -eta<=q<0. At y=1 the proof is the
same local/tail split as SCL3, using the power-log bound for the
even quotient. Now q-sigma>-1, so positive kappa-stable test
convolution is legitimate by absolute Fubini. It gives

    L_K(E_(q,a)/q)>=c S^(q-sigma),
    |L_K O_(q,a)|<=C S^(q-sigma).

For the negative even power, its cosine coefficient is positive and
asymptotic to -q. The stable-time derivative divided by q is uniformly
bounded by C S^(q-kappa). The odd derivative has the same bound
without the division. The oscillatory exponent kappa-q lies in a
compact subinterval of (1,2) because eta<1-sigma, so the two-integration-
by-parts proof used in SCL7 is uniform. A fixed sufficiently small b
therefore absorbs the normalized even transport, and a fixed large
M_* makes

    U_q=(M_*/q)E_q+O_q<=0

have a strictly positive regular generator plus the same positive
interface 2delta_0(D)|Y|^(1+q). Here the a=0 kinetic profile is
understood before the final regularization. Its bounds are

    |U_q(D,Y)|<=C_q |D|^(q/(1+sigma)),
    |partial_Y U_q(D,Y)|<=C_q |D|^((q-1)/(1+sigma)).

The second exponent is greater than -1 because q>-sigma. Thus NPT's
D-then-centered-Y regularization applies verbatim; alternatively
one can retain a>0 until after smooth Ito. The nonpositive terminal
potential is discarded as an upper bound. Choose one fixed negative
q additionally satisfying -q/(1+sigma)<beta. Buffered spatial PTC
pays its negative initial value and every finite-activity row error,
whose absolute second difference is bounded independently of the
mark by C_q |D|^(q/(1+sigma)).

This proves, under the STRICT full contrast condition SCL1,

    sup_delta E integral_s^T
              eta_delta(D_t)|Y_t|^(1+q)dt<=C,
    E sum_(meetings) |Y_tau|^q<=C,
    E integral_s^T
       (|Y_t|+(b|D_t|)^(1/(1+sigma)))^(q-sigma)dt<=C. (SCL14)

The same fixed-projection and small-full-mark extensions hold by
PLT. The equality case in SCL1 remains excluded. These are negative-
meeting-speed and joint-energy estimates for the actual law, not a
transfer of the ordinary Borel graph identity to meeting times.

## SCL9. Scalar amplitudes admit every finite contrast when sigma<1

There is a stronger proper-class conclusion when the mark dependence
is exactly scalar stable. Let `0<sigma<1` and suppose the actual
one-dimensional row is

    K_t(w)=a_t j_sigma(w),  lambda<=a_t<=Lambda,     (SCL15)

where j_sigma is normalized to Fourier symbol `-|xi|^sigma` and a_t
may depend on the entire actual past. No restriction on the finite
ratio Lambda/lambda is needed in this section. The same conclusions
hold if SCL15 is required only for small full marks and the remaining
row differs by a finite signed measure with the uniform bounds used
in SCL11 and SCL8. In particular the original stable upper bound on
the large marks supplies these bounds.

Here is the exact negative-power sign. With Fourier convention
`hat f(xi)=integral exp(-ix xi) f(x)dx`, set

    c(q)=-2 Gamma(1+q) sin(pi q/2).

For `sigma-1<q<0`, both q and q-sigma belong to (-1,0). Abel
regularization of the cosine integral gives

    Fourier(|x|^q)=c(q)|xi|^(-1-q),
    L_sigma |x|^q=-c(q)/c(q-sigma) |x|^(q-sigma).

Both c(q) and c(q-sigma) are positive. Consequently

    L_sigma(|x|^q/q)=T_sigma(q)|x|^(q-sigma),
    T_sigma(q)=-c(q)/(q c(q-sigma))>0,
    lim_(q->0-) T_sigma(q)=pi/c(-sigma)>0.          (SCL16)

The identity is distributional and pointwise away from zero; the
pointwise integral is absolutely defined there, and q-sigma>-1
also makes the right side locally integrable. Thus no singular
delta term is hidden in the positive convolution below.

Power-log domination of the second-difference quotient, using
`|q|<min(sigma,1-sigma)`, makes its stable integral continuous
through q=0. Therefore its positive-side value also has the same
strict positive limit. This supplies a two-sided small-power
interval with `T_sigma(q)>=c_sigma>0`.

For every actual scalar row,

    L_(K_t)(|x|^q/q)
       =a_t T_sigma(q)|x|^(q-sigma)
       >=lambda c_sigma |x|^(q-sigma).            (SCL17)

This is a direct signed identity before taking a lower bound; it
does not divide a Pucci lower bound by a negative number. The
positive kappa-stable TEST convolution, kappa=1+sigma, holds a_t
fixed and preserves SCL17 by absolute Fubini. No coefficients or
actual law are convolved. The normalized even transport estimate
and the odd absolute generator estimate in SCL8 are unchanged.
Choose b sufficiently small depending on lambda,Lambda,sigma,
then choose M_* sufficiently large. Both choices can be fixed as
q approaches zero through the allowed interval.

It follows that the positive small powers give the renormalized
buffered linear trace and BV-rank conclusions SCL1--7, and a fixed
negative power

    -min(sigma,1-sigma)<q<0,
    -q/(1+sigma)<beta

gives SCL14. The local-floor error and the centered regularization
are exactly those already paid in SCL8. The conditional negative
potential in `lower_activity_conditional_inverse_speed_exponential_count.md`
also applies: its additional time integral is finite because -q<sigma.
A positive small-power barrier supplies its other input. Hence all
speed crossing counts and actual rank total variations have the
conditional/buffered exponential bounds, and the time moduli, proved
there, for EVERY finite scalar amplitude contrast when sigma<1.

For isotropic scalar stable rows in d dimensions, fixed orthogonal
projection gives exactly the same normalized scalar stable row.
PLT therefore gives the corresponding fixed-direction pair and
rank conclusions. A small full-mark cutoff creates only the finite
projected error already handled there. This does not enlarge the
class to arbitrary mark-dependent rows at a fixed sigma: those
still require SCL1 (or another proved hypothesis). It also does
not extend this scalar argument to sigma>=1, where there is no
negative interval `sigma-1<q<0`. The unrestricted Borel trace and
Holder conclusions remain unproved in all of these proper classes.
