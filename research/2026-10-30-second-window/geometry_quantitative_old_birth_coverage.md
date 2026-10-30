# Quantitative old-birth coverage and nearly lossless entropy transfer

Date: 2026-10-30. Author: /root/label_geometry.
Status: complete actual-law estimate; independent reconstruction requested.
This uses the stable lower noise in GMS, not just an algebraic self-source
equation. The source-trace and unrestricted Holder conclusions remain open.

## QOC1. Compact increment marking on the GMS law

Use GMS's actual bounded-jump law Q on [0,T], with

    lambda<=k_t(w)<=Lambda for 0<|w|<R,

zero symmetric drift and no continuous velocity martingale. The compact
even increment receiver is J(dw)=q Gamma(w)dw, where Gamma is a smooth
probability density, positive throughout |w|<R and zero outside. Let
N be the selected count and W=2^(-N). Its compensator is exactly q dt.
Fresh marking seeds do not enter the original unmarked path/control.

Choose r0<R so Gamma(w)>=g0>0 for |w|<=r0. At an actual jump w in this
smaller ball, the conditional marking probability satisfies

    p_u=q Gamma(w)|w|^(d+sigma)/k_u(w)
                         >=c0 |w|^(d+sigma),
    c0=q g0/Lambda.                                  (QOC1.1)

For s>0 let

    r_s(path)=E[1-W_s|complete unmarked path/control]
              =1-product_(u<=s)(1-p_u/2).             (QOC1.2)

The product is defined because E sum p_u=qs. It is strictly below one
because every positive interval has an actual nonzero jump and its
marking probability is positive. The pointwise bound

    r_s>=p_u/2  for every actual jump u<=s             (QOC1.3)

is the quantitative input below.

## QOC2. A stretched-exponential small-density tail from actual jumps

Put

    theta=sigma/(d+sigma)>0.

For z>0 sufficiently small, set epsilon=(2z/c0)^(1/(d+sigma))<=r0/2.
If r_s<z, (QOC1.1)--(QOC1.3) imply that there was NO actual jump with
epsilon<=|w|<=r0 during [0,s]. The predictable intensity of that annular
count is at least

    lambda integral_(epsilon<=|w|<=r0)nu_sigma(dw)
                                      >=c1 epsilon^(-sigma).

For an adapted counting process with intensity at least a deterministic
l>0, its survival probability is at most exp(-ls). This follows either
by the compensated no-jump indicator and Gronwall, or by its elementary
survival hazard inequality. No independence from future controls is
assumed. Consequently

    Q(r_s<z)<=exp[-c2 s z^(-theta)]                 (QOC2.1)

for all sufficiently small z, with structural constants depending also
on the fixed compact receiver. This argument remains valid conditional
on every admitted initial history and on either nonzero initial color.

Integrating (QOC2.1) gives, for every p>0,

    E r_s^(-p)<=C_p[1+s^(-p/theta)],                 (QOC2.2)

and for 0<s<=T, after decreasing c>0 if necessary,

    E exp[c s r_s^(-theta)]<=C_T<infinity.           (QOC2.3)

The contribution from z above the fixed threshold is harmless. For
example, (QOC2.2) follows by the change of variable y=c s z^(-theta)
in the inverse-moment tail integral. For (QOC2.3), choose c<c2 and
integrate the exponential moment against the tail in (QOC2.1).

There is no deterministic pointwise lower bound for r_s. The estimates
deteriorate as the retained old age s tends to zero, as they must.

## QOC3. The same bounds hold after every future observation

For t>=s define the actual old-birth cohort

    H^s_t=E[(1-W_s)delta_(Z_t)],       rho_t=Law_Q(Z_t).

For any nonnegative future unmarked-path functional F,

    E[(1-W_s)F]=E[r_s F].                             (QOC3.1)

Thus the density b_s(t,z)=dH^s_t/d rho_t is E[r_s|Z_t=z]. More generally
the same formula holds for any future observation O, including the
physical-time/position observation and the full phase observation.
Convexity and conditional Jensen imply

    E[b_s(O)^(-p)]<=E[r_s^(-p)],
    E exp[c s b_s(O)^(-theta)]
                         <=E exp[c s r_s^(-theta)].  (QOC3.2)

The exponential-inverse function is convex on (0,infinity): x^(-theta)
is convex and the exponential is convex increasing. Consequently the
old cohort's phase and base density ratios satisfy (QOC2.2)--(QOC2.3)
uniformly at all future times t>=s. The same is true after choosing a
time uniformly in any fixed subinterval of [s,T], and separately for
each normalized initial color.

Relative to the uniformly comparable population mu=E[(2-W_t)delta_Zt],
the old density is b_s divided by a factor between one and two. Hence
the same conclusions hold with fixed adjusted constants. This upgrades
the inherited qualitative old-birth equivalence to quantitative bounds
on a single actual law; it does not identify the conditional rows of
different age/history populations.

## QOC4. Exact old mass and entropy comparison

The selected random measure has deterministic compensator q Gamma(w)dw dt.
Its finite-rate exponential formula identifies N as Poisson of rate q,
relative to the retained filtration. In particular

    B_s:=E(1-W_s)=1-exp(-qs/2)>0.                    (QOC4.1)

Fix one future phase or base observation convention, with its original
probability law Q0. Let Qs be the normalized old-cohort law. Its density
is b_s/B_s relative to Q0. For any probability P absolutely continuous
with respect to Q0, put D=D(P||Q0). If D<infinity, then

    D(P||Qs)=D+log B_s+E_P log(1/b_s).               (QOC4.2)

The last expectation is finite and satisfies the stronger bound

    E_P log(1/b_s)
        <=(1/theta)log[(D+log C_T)/(c s)],            (QOC4.3)

with constants enlarged so the logarithm's argument is at least one.
Indeed the entropy variational inequality applied to c s b_s^(-theta)
and (QOC3.2) gives

    c s E_P b_s^(-theta)<=D+log C_T.

Apply Jensen to the logarithm to obtain (QOC4.3). The entropy variational
inequality itself follows from nonnegativity of relative entropy against
the probability obtained by exponentially tilting Q0; bounded truncations
and monotone convergence justify the unbounded test.

Conversely, since b_s<=1,

    D(P||Q0)<=D(P||Qs)-log B_s.                       (QOC4.4)

Thus changing from the original prior to the old-birth prior costs only
an ADDITIVE logarithm of the already available entropy, plus fixed
positive-age constants. This is sharper than a generic Holder transfer.

Normalizing mu on the same observation window gives a probability Qmu
with density relative to Q0 between 1/2 and two. Therefore

    |D(P||Qmu)-D(P||Q0)|<=log 2                     (QOC4.5)

whenever one of these entropies is finite. This identifies the precise
entropy relation between the original, old-birth and 2-W populations.

## QOC5. Quantitative source-base comparison

For the bounded source lambda=(q/2)E[W_t delta_Xt]dt and m=pi_(t,x)mu,
write p(t,x)=E[W_t|t,X_t=x]. Its source coefficient is

    a=(q/2)p/(2-p),       0<a<=q/2.

Since a>=(q/4)p, conditional Jensen and the Poisson exponential moment
give, for every r>0,

    integral_(0,T) a^(-r) dm
      <=2(4/q)^r T exp[qT(2^r-1)].                   (QOC5.1)

Here p^(-r)<=E[W_t^(-r)|t,X_t], and W_t^(-r)=2^(rN_t). The same
bound applies to phase observations if the corresponding conditional
source-base ratio is being used; no receiving-phase domination is meant.

If Qlambda is lambda normalized on a nonzero finite base window and Qmu
is m normalized there, then for any P with D_mu=D(P||Qmu)<infinity,

    D(P||Qlambda)
       <=(1+1/r)D_mu+C_(r,window),                  (QOC5.2)

where the constant is explicit from (QOC5.1), the two masses and q.
The proof is the entropy variational inequality for r log(1/a), together
with the exact logarithmic density-ratio formula. In the reverse
direction lambda<=q m/2 gives

    D(P||Qmu)<=D(P||Qlambda)+C_window.               (QOC5.3)

Thus finite/uniform BASE entropy can be transferred in both directions.
This does not compare lambda B to the PHASE occupation: the receiving
phase source may still be singular relative to it.

## QOC6. Consequences for recent cohorts and the exact remaining limit

For a fixed retained birth source of mass L>0, its normalized recent
cohort C_h/L satisfies h C_h<=beta<=rho. On an observation window of
original mass M, its entropy relative to the normalized original phase
or base prior is at most log[M/(Lh)]. Equations (QOC4.2)--(QOC4.5) yield

    D(C_h/L || normalized old H^s)
      <=log(1/h)+(1/theta)log log(e/h)+C_(s,window,L), (QOC6.1)

after adjusting constants for all admitted small h. It retains the
leading logarithmic cap, with only a logarithmic-logarithmic transfer
cost. It does not make the recent family uniformly integrable.

A retained source-base measure lambda0<=lambda likewise has finite
entropy relative to normalized rho, mu and H^s, with constants depending
on its positive mass and the fixed window. This allows the base incoming
source term to be estimated by a finite entropy constant even when using
the conservative OLD population as denominator. It does not pay any
receiving-velocity logarithm after removal of velocity observation.

The RSE/EPD necessary superlogarithmic signed production remains. The
new transfer estimates do not provide an O(log(1/a)) upper bound for that
production, nor a postjump trace of the recent-count posterior. At a
selected jump, the actual pathwise recent weight increases by c_j/h;
its ordinary occupation posterior cannot be evaluated at that Palm
receiving phase without a new trace theorem. This is exactly the source
term which may retain log(1/R(h))/h after velocity observation.

## Provenance and scope

GMS supplies the genuine truncated stable law and compact increment
source. USP supplies the 2-W population. EBS/OBS supplied the conditional
fresh-seed product and qualitative old-cohort equivalence. The new use
of the stable lower bound is (QOC2.1), followed by exponential-inverse
posterior control and the additive-logarithm entropy transfer. These are
actual-law quantitative results, not a source-only counterdiagnostic.
