# Actual history labels retain the positive weighted partner identity

Date: 2026-11-02. Author: `/root`.
Status: complete auxiliary calculation; independent audit requested.
This extends AES to the actual source age/count label. It supplies a
positive TAG-WEIGHTED velocity-pressure clock. It does not remove the
inverse velocity gap from the signed tagged transport current.

## HLS1. A sufficient actual semimartingale-label scope

Retain AES's scalar bounded-jump kinetic martingale law on a compact
buffered interval [a,b], bounded bracket, H6 velocity moment, every-time
nonatomic spatial laws, and the WCP small-mark hypotheses. No whole
ordinary graph is needed for the identity below.

Let T be a nonnegative actual cadlag history label. Suppose that T
and VT are special semimartingales with decompositions

  dT=b_T dt+dM_T,
  d(VT)=b_VT dt+dM_VT,                              (HLS1)

where the martingale parts are true integrable martingales after the
stated moment localization. Require joint stochastic continuity at
deterministic times, and the uniform moment bounds

  sup_t E[|T_t|^2+|V_t T_t|^2+|b_T(t)|^2+|b_VT(t)|^2]<infinity.
                                                               (HLS2)

An essential supremum in t suffices for the drift terms. For meeting
identification also require that T has no jump at a transverse meeting
with an independent actual partner and that sup_t T_t has arbitrarily
high finite moments. Bounded T is sufficient for this last condition.
The source labels in HLS5 satisfy these requirements. These explicit
conditions avoid treating an arbitrary bounded Borel path label as
a semimartingale or asserting an unproved source drift.

Define deterministic cumulative functions

  U_T(t,x)=E[T_t 1_(X_t<=x)],
  G_T(t,x)=E[b_T(t)1_(X_t<=x)],
  U_VT(t,x)=E[V_t T_t 1_(X_t<=x)],
  G_VT(t,x)=E[b_VT(t)1_(X_t<=x)].                   (HLS3)

With the ACTUAL first path left unsmoothed, set

  P_T(t)=U_T(t,X_t)-U_T(a,X_a)-integral_a^t G_T(r,X_r)dr,
  P_VT(t)=U_VT(t,X_t)-U_VT(a,X_a)
                                      -integral_a^t G_VT(r,X_r)dr.
                                                               (HLS4)

These are continuous adapted, deterministically bounded primitives.
Their boundedness follows from the uniform first moments and the
integrated first moments of the drifts, not from a pathwise cap on T.

## HLS2. Exact all-time identity

For an independent copy (X',V',T') define the conditional positive
weighted meeting clock

  Z_T(t)=E'[sum_(a<r<=t, transverse meetings)
                    |V_r-V'_r| T'_r | whole first path].       (HLS5)

Then, outside one null set of first paths, simultaneously for all t,

  Z_T(t)=V_t P_T(t)-integral_a^t P_T(r)dV_r-P_VT(t). (HLS6)

The right side has a continuous increasing version. On any actual
first-path source interval [tau,tau+h] it therefore has the same
stochastic cocycle form as AES13. The running-maximum freezing
estimate AES14 applies to its continuous adapted prefix A_T without
assuming that A_T has bounded variation.

For any 1<=p<6, the total clock in HLS5 has finite p moment under
the displayed count-label moment hypothesis. No uniformity as the
age parameter h tends to zero is claimed here.

## HLS3. Proof by smoothing only the partner position

Let F_e be a Gaussian CDF with density g_e and replace each indicator
in HLS3 by F_e(x-X_t). The true product formula for
T'_t F_e(x-X'_t) gives

  partial_t U_T,e=G_T,e-E[V'_t T'_t g_e(x-X'_t)].    (HLS7)

There is no jump correction with position, which is continuous FV.
The same argument for V'T' uses its ENTIRE drift b_VT and flux
(V')^2 T'. In particular one must not substitute V'b_T for b_VT
unless the actual predictable jump covariance has been checked.
The flux is integrable under the given moments: Cauchy--Schwarz
controls E|V'^2 T'| by E|V'T'|^2 and E|V'|^2.

Evaluation at the absolutely continuous first position gives

  dP_T,e=E'[(V-V')T'g_e(X-X')]dt,
  dP_VT,e=E'[(V-V')V'T'g_e(X-X')]dt.

These are continuous FV processes at fixed e. Product integration
by parts with the first velocity therefore yields exactly

  V_t P_T,e(t)-integral_a^t P_T,e dV-P_VT,e(t)
       =E' integral_a^t (V-V')^2 T'g_e(X-X')dr.     (HLS8)

Every drift term remains present through the definitions HLS3--4.

The compact-time nonatomicity modulus omega_X(delta) from AES is
uniform. For ANY of T,VT,b_T,b_VT, the corresponding signed measure
has interval mass in absolute value at most its uniform L2 norm
times omega_X(delta)^(1/2). Consequently all four cumulative
convolutions converge uniformly in x and (essentially for the drifts)
uniformly in t. The resulting primitive errors are deterministically
uniform in time along every first path. Stochastic continuity and
uniform integrability give continuity of the cumulative values in t.

AES's bounded-bracket maximal inequality then passes the stochastic
integral in HLS8 in supremum L2; the product endpoint converges in
the same norm. The limiting combination is continuous because the
two first-velocity jump terms cancel. Positivity follows from a
uniformly almost-surely convergent subsequence of the positive tubes.

## HLS4. The actual weighted meeting identification

For bounded T', WCP's fixed-nonzero-speed pathwise change of variables
retains T'_r at a meeting because this label is continuous there.
Its low-speed error is bounded by sup T' times the already paid
unlabeled error. For an unbounded count label, first truncate only
the label in this IDENTIFICATION argument, at sup T'<=L; no drift
formula for a nonadapted truncation is asserted. The tail is bounded
by Holder using the WCP sixth moment of the unlabeled Gaussian tube
and the arbitrarily high moments of sup T'. The same estimate applies
to the actual unlabeled meeting clock by Fatou.

Thus the labeled tubes converge in L1 and, by Holder and the H6
bound, in Lp for every p<6. Conditioning on the first path contracts
these norms. Equality on a countable dense set of deterministic
times identifies the right-continuous conditional cumulative with
the continuous expression in HLS6 at all times. Actual random source
endpoints are substituted only after this indistinguishability has
been proved. No future-event conditioned compensator is used.

## HLS5. Both actual source labels meet the assumptions at fixed age

### Multiplicative normalized source under its actual tilted law

Use BCR's Q law and label T=B_h, with 0<=B_h<=1/h. Its selected
A rate is 2 lambda; its reset is (B_pre+1/h)/2 and its between-event
drift is -B/h. Hence

  b_T=lambda/h-(1/h+lambda)T,
  b_VT=V[lambda/h-(1/h+lambda)T].                    (HLS9)

The equality for b_VT uses the zero mean of the even A mark: the
predictable jump covariance of T and V is exactly zero. The reset
is mark-independent and the other jumps leave T unchanged. All
HLS2 moments follow from the cap and the ordinary velocity moments.
T jumps only at genuine A velocity jumps, so WCP's no-jump-at-meeting
statement applies. No new tilt or post-source continuation is chosen.

### Additive source under the original law

Use ASP's T=B_h=sum h^(-1)exp(-age/h), with genuine constant-rate
selected births. Then

  b_T=(lambda-T)/h,
  b_VT=V(lambda-T)/h.                             (HLS10)

Again the cross drift is zero by the even actual mark. There is no
deterministic cap. The bound sup T<=N_A(b)/h supplies all fixed-h
label moments. H6 for V and count moments imply HLS2, for example
E|VT|^2 <= (E|V|^4)^(1/2)(E|T|^4)^(1/2). The same estimates pay the
drifts. Count jumps occur at A velocity jumps, and deterministic-time
stochastic continuity follows from the bounded A rate and the
velocity bracket estimate. Thus HLS6 holds for the uncapped original
ASP label as well.

## HLS6. Exact relation to the unpaid signed tag current

The clock just proved is positive and weights each actual pair by
|V-V'|T'. Adding the same construction with the two particles
interchanged gives the nonnegative averaged-tag pressure weight
(T+T')/2. This is a legitimate all-row positive measure with the
source chronology retained. It can be bounded by positive source
clock estimates with the appropriate fixed-h label moments.

The base entropy current, however, contains Cov(T,V). In pressure
coordinates it uses the secant (T-T')/(V-V'), not the averaged tag.
Neither HLS6 nor its symmetric version divides by V-V'. The fact
that T has finite-variation birth/death paths does not turn P_T into
a finite-variation rank primitive. In particular the two operations

  weighted meeting identification, and
  passage to an unweighted signed tagged rank flux

remain distinct. Direct TTC's posterior derivative commutator and
its pressure-label mass defect are not removed by HLS6. A closing
argument must still pay those terms or derive the signed nonlinear
entropy current by another actual-law identity.

Supporting versions: AES bd8d836d137b6a4711e26ef4ac6fa45b6b5ee3b8;
ASP 6f025da1e7d5bfcc529965bae51f471fc5e10d4e;
BCR 9adf2e6c7203309204d76607863798231a1ff216;
WCP 5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca.

## Normalization correction recorded during the same window

At 15:29 UTC the direct worker detected that the explicit BCR application in HLS9 had omitted the factor 1/h in its injection. The correct drift is lambda/h-(1/h+lambda)T, since the reset jump is (1/h-T_pre)/2 at rate 2lambda, in addition to decay -T/h. The product drift has the same correction. The original BCR formula a_h kappa_h equals lambda/h and was already correct. HLS1--8 are stated for the full actual drifts and are unchanged; the fixed-h integrability application remains valid. The earlier application display and the audit that repeated it must not be used without this correction.
