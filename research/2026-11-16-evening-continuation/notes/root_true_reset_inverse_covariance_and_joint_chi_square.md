# A true-reset inverse-covariance bound at the critical spatial scale

Date: 2026-11-17 UTC. Author: /root.
Identifier: **TRP26**, version 2, with the full v1 written audit.
Status: complete actual ordinary-law estimate at positive observation
width. It does not prove a uniform zero-noise budget or communication.

The estimate is

    int m_epsilon(t,y) tr(Sigma_epsilon(t,y)^(-1)) dy
                                             <=C/epsilon.       (TRP1)

It holds away from the genuine initial birth, with the SAME complete
natural law and its actual constant-rate reset. No accelerated reset
or artificial recent population is substituted into the ordinary law.
The normalized last-reset component is used only in an exact mixture
decomposition. A joint chi-square comparison pays rare output ratios.

## 1. Full natural law, moments, and observation

Fix one genuine birth S and its ordinary conservative NLA continuation.
The original increment-even multiplier q satisfies lambda<=q<=Lambda
relative to nu_d(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Its natural jump
measure is

    Q(t,x,v,w)nu_d(dw)
       =q(t,x,v,w) g(v+w)/g(v) nu_d(dw),
    g(v)=c<v>^(-d-sigma).

All canonical drift terms and all receiving marks remain.
The genuinely marked physical channel is
a_*(Pi_eta-Id), a_*>0, with eta proportional to g^2.
The initial velocity at S is eta, independent of its actual initial
spatial measure. No density of that spatial measure is required.

Assume d+2sigma>2. Choose fixed powers

    max(d,2)<r<p<min(d+2sigma,2r).                     (TRP2)

The inherited NML gives uniform complete path moments of every strict
order below d+2sigma. These apply to the ordinary path, and uniformly
in initial position/time to any fresh eta product leg. If the original
dimension does not meet the second-moment condition, NML's exact FIXED
dimension lift may be performed first, rebuilding every natural object.
No dimension varies with epsilon or the native contradiction defect.

Use the raw spatial Student observation

    K_epsilon(z)=c_(d,r) epsilon^(-d)<z/epsilon>^(-r),
    m_epsilon(t,y)=E K_epsilon(y-X_t), 0<epsilon<=1.    (TRP3)

Its posterior mean/covariance are those of the actual V_t conditional
on this noisy X. Second moments are finite at every output: K is bounded,
the actual second moment is finite, and its output density is positive.
Work on a fixed strip S+tau<=t<=S+H with tau>0. Constants may depend
on tau,H and the declared fixed structural parameters.

## 2. The exact residual continuation and last-reset mixture

Remove only the marked finite physical channel and define

    L_res=L_Q-a_*(Pi_eta-Id).                          (TRP4)

This is the positive remaining jump kernel with its correct induced
canonical drift. It is not asserted to be increment-even. A residual
leg of age a is exactly a full natural leg conditioned on no selected
marked reset in that age. Its path law is

    dP_res=e^(a_*a) 1_{N_a-N_0=0} dP_full.             (TRP5)

The constant reset construction gives probability e^(-a_*a) conditional
on the initial history. Future trajectories are NOT independent of the
reset times. Identity TRP5 retains their dependence and only conditions
on the explicitly stated no-reset event.

It follows that fresh-product residual path moments are at most
e^(a_*H) times the corresponding NML moments. For any fixed bounded
C_b^2 feature beta,

    L_res beta=L_Q beta-a_*(eta beta-beta),
    Gamma_res beta<=Gamma_Q beta.                    (TRP6)

Thus the full bounded-feature generator and square bounds persist.

For 0<a<=h<=t-S let nu_a^t be the probability law obtained by drawing
the ACTUAL parent X from mu_(t-a)^X, drawing a fresh eta receiver,
and following L_res through time t. It describes exactly the
continuation after a reset at t-a with no later marked reset.

Put

    alpha_h=1-e^(-a_*h),
    w_h(a)=a_*e^(-a_*a)/alpha_h,  0<a<h,
    nu_h^t=int_0^h w_h(a)nu_a^t da.                    (TRP7)

The last-reset decomposition of the actual ordinary law is

    mu_t=(1-alpha_h)mu_(none,h)^t+alpha_h nu_h^t.       (TRP8)

The first term is its no-reset continuation from the actual mu_(t-h).
It is a probability law. TRP8 follows either from the marked last-reset
compensation, with the no-later-reset event retained, or from the
variation-of-constants formula for TRP4. The weights use the TRUE
rate a_*, never h^(-1). Write n_a,n_h for the noisy spatial densities
of these component laws.

## 3. Uniform compact Gram for sufficiently young residual legs

Choose smooth compact 0<=chi<=1 positive on an open ball, and let

    psi(v)=(1,v),
    G_eta=int chi(v)psi(v) tensor psi(v)eta(v)dv>0.     (TRP9)

Strict positivity follows because no nonzero affine polynomial
vanishes on that open ball.

Here is the needed young-leg comparison with its parameter dependence.
Fix any 0<theta<min(1,p-r) and put alpha=1-r/p>0.
Condition only on the INITIAL position and history of a fresh residual
leg. For its displacement Z_a=int_0^a V_s ds, NML/TRP5 give
E|Z_a|^p<=C a^p. The Student shift ratio is bounded by
C<Z_a/epsilon>^r. If a<=c_0 epsilon, a fixed positive fraction
of paths have |Z_a|<=epsilon, so

    E K_epsilon(y-X_a)>=c K_epsilon(y-X_0).           (TRP10)

For a fixed bounded C_b^2 beta, TRP6 and the martingale decomposition
give E|beta(V_a)-beta(V_0)|^2<=Ca. The same two-term decomposition
as RPO, followed by Holder at exponents p/r and p/(p-r)>=2, yields

    |E[beta(V_a)|Y=y, initial history]-eta beta|
             <=C[a^alpha+(a/epsilon)^theta].          (TRP11)

For clarity, the first term compares beta(V_a) with beta(V_0) under
the SAME terminal kernel and uses its bounded L2 increment. The second
compares the terminal kernel with the initial one, using

    |K(y-x-z)-K(y-x)|
       <=C K(y-x)|z/epsilon|^theta<z/epsilon>^r.

The moment r+theta<p pays this term. The future is averaged, not frozen
and then treated as independent of the velocity. TRP10 pays the
denominator. All constants are uniform in the actual initial x/time.

Apply TRP11 to the finite compact smooth test list
chi, chi v_j, chi v_jv_k. Choose a FIXED c>0 sufficiently small that,
for h=c epsilon, 0<epsilon<=1 and a<=h, its error is below half the
smallest eigenvalue of G_eta. Reduce c further so that c<=tau/2;
then h=c epsilon lies inside the positive-age strip for EVERY
epsilon<=1. This changes only the allowed tau-dependent constant.
Integrate the unnormalized estimates
first over the actual parent X and then over w_h. One obtains at
EVERY output

    E_(nu_h^t)[chi(V)psi(V) tensor psi(V)|Y=y]>=c_G Id. (TRP12)

Testing this block on (-b dot z,b), for arbitrary vectors b,z,
and using chi<=1 proves

    Sigma_(nu_h^t)(y)>=c_G Id.                        (TRP13)

Here z may be the actual conditional mean because the second moment
is finite. This is a compact-block lower floor; no unbounded conditional
upper moment or proximity of the full covariance to Sigma_eta is used.

## 4. Translated Student chi-square and actual joint coupling

For the probability density K_1(z)=c<z>^(-r), define
D_chi(f||g)=int(f-g)^2/g. Then

    D_chi(K_1(. -delta)||K_1)
                        <=C(|delta|^2+|delta|^r).     (TRP14)

For |delta|<=1, the fundamental theorem of calculus and
|grad K_1|<=C K_1, together with the bounded relative ratio of
unit translates, give the quadratic bound after integration.
For |delta|>=1, the Student ratio gives

    int K_1(u)^2/K_1(u+delta)du<=C<delta>^r,

and the r-power bound follows. Thus both small and large translations
are covered without a hidden tail cutoff.

For fixed a, construct an AUXILIARY COUPLING solely to compare the
two marginal spatial densities. Draw the actual old parent phase
from mu_(t-a). Continue its original velocity under the actual FULL
law to obtain X_old(t), whose marginal is mu_t^X. From the SAME
old parent X, independently draw eta and continue the RESIDUAL
law to obtain X_new(t), whose marginal is (nu_a^t)^X.
The original parent's velocity has NOT been replaced in X_old.

The NML full-path moment and TRP5 give, for j=2 and j=r,

    E|X_old(t)-X_new(t)|^j<=C a^j.                    (TRP15)

The ordinary bound is unconditional over its actual parent, using
the original full path from S. The fresh residual bound is uniform
in its initial position and time. No independence of the actual
reset count and velocity trajectory is used.

Pointwise Cauchy--Schwarz under this coupling gives

    m(y)^2/n_a(y)
      <=E[K_epsilon(y-X_old)^2/K_epsilon(y-X_new)].

Integrating and using TRP14--15 yields

    int m^2/n_a
       <=1+C[(a/epsilon)^2+(a/epsilon)^r].             (TRP16)

This is the chi-square data-processing estimate written explicitly.
It pays output ratios in the INTEGRAL required below, without a
pointwise reciprocal-output floor or an epsilon^(-r) rare-output loss.

Since x->1/x is convex, the age mixture satisfies

    int m^2/n_h
       <=int_0^h w_h(a) int m^2/n_a da<=C             (TRP17)

whenever h=c epsilon. All observations here use the same K_epsilon.

## 5. The ordinary inverse-covariance estimate

At output y, the last-reset component in TRP8 has posterior weight

    w(y)=alpha_h n_h(y)/m(y),  0<w(y)<=1.

The law of total covariance and TRP13 imply

    Sigma_mu(y)>=w(y)Sigma_(nu_h)(y)>=c_G w(y)Id.      (TRP18)

Thus the ordinary observed covariance is positive definite at every
output even without a ridge. Matrix order and TRP17 give

    int m tr(Sigma_mu^(-1))
       <=d/(c_G alpha_h) int m^2/n_h
       <=C/alpha_h<=C/epsilon.                       (TRP19)

For the last inequality choose epsilon small enough that h=c epsilon<=tau.
The rate alpha_h is comparable to h uniformly on the fixed horizon.
Adding any positive covariance ridge only decreases the inverse,
so the bound is also uniform in zeta>=0.

This proof uses the SAME actual ordinary law throughout. Its
short residual components are exact disintegrations of its marked
history. The auxiliary coupling in Section 4 estimates a scalar
divergence between marginals and does not replace either evolution.

The same normalized statement applies separately to any nonzero
original color fiber whose initial receiver is eta: NML's conditional
birth constants are uniform. An aggregate near-bit error is never
divided by a rare-color mass. No harmonic-error estimate is required.

## 6. Precise determinant consequence and critical limitation

On a fixed strip, NPB's un-ridged positive determinant budget is

    B_plus,epsilon
       =int m^(1+1/d)(det Sigma)^(1/d) dt dy<=C.       (TRP20)

It follows directly from the complete full-law positive tensor and
its actual endpoint/drift bounds; alternatively let the NPB ridge
decrease to zero at fixed epsilon. The kernel remains the same raw
spatial Student kernel. Integrating TRP19 pays

    int m(det Sigma)^(-1/d) dt dy<=C/epsilon.

The logarithmic half-half interpolation therefore gives, for
q_0=1+1/(2d),

    int m_epsilon^(q_0) dt dy<=C epsilon^(-1/2).       (TRP21)

This improves the finite-p endpoint power obtained from the
logarithmic entropy alone, but is NOT uniform at vanishing width.

On a fixed time strip and a spatial ball of radius epsilon,
ordinary Holder uses spatial volume epsilon^d and gives exponent

    d(1-1/q_0)-1/(2q_0)=0.

Thus TRP21 gives no positive spatial concentration power at that
matching scale. It does not establish a spatial density, overlap,
or the exact Holder target. No interpolation limit may discard
this critical loss.

For the translation part of THIS certificate, a general age h
costs h^(-1)[1+(h/epsilon)^2+(h/epsilon)^r].
Its optimum has h comparable to epsilon. Moreover the compact
Gram proof itself uses h<=c epsilon. This describes the limitation
of the displayed short-last-reset certificate, not an impossibility
theorem for longer native chronology or another observation.

## 7. Provenance and continuation

- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  the actual natural law, marked constant reset, true product birth
  and full continuations. No independent endpoint process is supplied.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758:
  sharp full path/count moments and exact fixed-dimensional lift.
- RPO26 v2, ec9cdb5a1be2e221940719be5f2ab638778a3212:
  young-leg Student conditioning and compact-block Gram argument.
  TRP applies these to the exact residual last-reset components.
- NGR26, ccbf0de08ae560f6d7150aa7c16639587e68caed:
  earlier true-last-reset Gaussian-velocity output floor. Its
  velocity observation and current-transfer purpose are distinct.
- NPB26 v2, c5772d2f513c6cbff58ea8ce57999e0ec08ff8a7,
  and LME26: positive determinant budget and conditional interpolation.

Root derived the last-reset mixture/chi-square certificate after the
logarithmic endpoint calculation. The native worker checked residual
moment compatibility, and the challenge worker checked the proposed
coupling and mixture before the frozen proof was written. A separate
complete written audit is requested; these preliminary checks are
not mislabeled as wholly independent discoveries.

The next action is to exploit more than a short last-reset component
or improve the signed pressure/source chronology so that a uniform
zero-noise budget or native communication follows. TRP19 alone is
exactly critical for the stated determinant route.

Storage: GitHub blob only while the local runtime is unavailable.
Root owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.

## Version history

Version 2 makes the already allowed positive-age choice c<=tau/2 explicit,
so h=c epsilon<=tau/2 for every epsilon<=1. The complete v1 proof and
its separate audit are otherwise unchanged. Preserve v1 fc5e1223aa0cfe5aa211609131fdb15df498462e.
