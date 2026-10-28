# Actual-source coarea in moving frames and the missing line-time trace

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: auxiliary positive projection theorem plus an exact non-implication.
This does not assert absolute continuity of physical-time-retaining spatial
occupation.

Source checked in full at main 334618b78943dc99502a3a640645c4ce9b95ac32:
research/2026-10-28-window/label_rigidity_critical_hyperplane.md (CHX),
Git blob bb58c0655d632c0699c0adfedfcb3b70d8d68abc. In particular CHX2's
actual-law conditional escape is used below with an x-independent target.
OSD was also checked in full: label_rigidity_original_law_spatial_domination.md,
Git blob 40a62e217e9118f54d889d1f7dd9528051782d2c.

## MFC1. Actual stable velocity cannot equal a past-known moving target

Let (X,V) be a real adapted conservative kinetic law on [s,T], X'=V,
with cadlag V, zero symmetric-truncation drift, no continuous velocity
martingale part, and actual predictable increment-even compensator

    lambda |w|^(-1-sigma) <= K_t(w) <= Lambda |w|^(-1-sigma),
    0<sigma<2.

If C is any finite F_s-measurable random variable and t>s is deterministic,
then

    P(V_t=C)=0.                                         (MFC1.1)

Indeed fix small delta<t-s. CHX2 applies conditionally on F_(t-delta) to
the x-independent target C. For one sufficiently large fixed M it supplies
an original-law event of conditional probability at least p_*>0 on which
|V_t-C|>=3M delta^(1/sigma)/4. Both M and p_* are independent of delta
and C. Thus P(V_t=C | F_(t-delta))<=1-p_*.

The event {V_t=C} is F_(t-)-measurable modulo a null set: C is known at s
and V has no fixed-time jump. Upward convergence of conditional
expectations as delta decreases to zero then forces its probability to
vanish. This is the CHX4 mechanism, not an assertion of a terminal density.
It works equally well for every finite target C(t) measurable with
respect to F_s, with arbitrary deterministic-time dependence.

## MFC2. Every past-known absolutely continuous frame has pathwise AC projection

Let g be an F_s-measurable random element of C([s,T]) whose paths are
absolutely continuous. Fix a jointly measurable finite derivative version
c(t)=g'(t) for dt times P-a.e. (t,path); use any finite default elsewhere.
For example difference quotients give such a version. Since the whole
frame is known at s, c(t) is F_s-measurable for each t. Fubini and MFC1 give

    integral_s^T 1_{V_t=c(t)}dt=0, almost surely.       (MFC2.1)

Put Y_t=X_t-g(t). This is absolutely continuous with Y'=V-c a.e.
Consequently, almost surely, its time-erased occupation is absolutely
continuous with respect to ordinary one-dimensional Lebesgue measure:

    (t |-> Y_t)_# [1_(s,T)(t)dt] << db.                (MFC2.2)

The claim is PATHWISE for the specified frame, hence is preserved under
arbitrary fixed nonnegative bounded path weights, including future events.
No martingale property under those weights is needed.

Here is the exact coarea argument. For any absolutely continuous real
function y on a compact interval, the one-dimensional area formula gives

    integral h(t)|y'(t)|dt
       = integral_R sum_{t:y(t)=b} h(t) db

after discarding the derivative-exceptional time-null set. Critical times
{y'=0} have image of Lebesgue measure zero, again by the area formula.
Thus the only possibly singular part of y_#dt is the pushforward of
1_{y'=0}dt. If y'!=0 a.e., that part vanishes. Equivalently, its density is

    L_y(b)=sum_{t:y(t)=b, y'(t) exists and is nonzero} 1/|y'(t)|

for Lebesgue-a.e. b, and integral L_y(b)db=T-s. This formula is an
almost-every-level statement. It does not specify the trace at one
prescribed exceptional level.

No velocity moment is needed. Each cadlag velocity path is bounded on the
compact interval, and g has finite total variation. The standard area
formula for absolutely continuous real functions can also be obtained by
partitioning the noncritical domain into countably many pieces where y
is bi-Lipschitz and using the elementary change-of-variables formula.

## MFC3. Independent opposite paths are permissible known frames

Take independent copies under the two initially tagged laws Q_0,Q_1.
Initial-tag conditioning preserves each actual compensator because the
tag is measurable at the initial time. Enlarge the filtration for copy 0
by the ENTIRE independent path of copy 1, revealed at s. Independence
preserves copy 0's compensator and martingale identities in this enlarged
filtration. Therefore g(t)=X^1_t is a legitimate past-known frame.

MFC2 gives, for the independent pair,

    [t |-> X^0_t-X^1_t]_#dt << db, almost surely.       (MFC3.1)

The same is true in the reversed role. This supplies actual-source
non-tangency for the relative path; it does not move a conditional
crossing-time statement from almost every level b to the level b=0.
The reference path must be independent for this enlargement argument.
An arbitrary coupling revealing the other whole path can destroy the
actual compensator and is not permitted here.

## MFC4. Random slope averaging is automatic geometry

Let A have an independent Lebesgue density h and be revealed initially.
Even WITHOUT any stochastic source, for any absolutely continuous X with
X'=V, Fubini gives

    integral h(a) da integral_s^T 1_{V_t=a}dt=0.

Thus averaging time-erased occupations of X_t-a t over an independent
slope automatically produces an absolutely continuous measure on line
space (a,b), where b=X_t-a t. Actual stable noise is needed in MFC1 to
remove an exceptional FIXED slope or general past-known frame, but is
not needed for this almost-every-slope averaging fact.

The exact measure retaining all coordinates is

    M(da,dt,db)=h(a)da mu(dt,d(b+a t)),                (MFC4.1)
    mu(dt,dx)=E[delta_(X_t)(dx)]dt.

For any h positive on a set of positive finite measure,

    M << da dt db   if and only if   mu << dt dx.     (MFC4.2)

One direction is ordinary shear of null sets. For the other, if N is a
physical spacetime-null set, its lifted inverse-shear set has da dt db
measure zero, while its M mass is (integral h)mu(N). Therefore mu(N)=0.
Averaging over a and then erasing t may make the (a,b)-marginal regular;
it does not establish (MFC4.2). Knowing A at the initial time does not
change this measure-theoretic equivalence.

The remaining disintegration has the form

    M(da,dt,db)=p(a,b) da db k(a,b,dt).

The missing estimate is precisely k(a,b,.)<<dt for almost every line
with p(a,b)>0. A density or lower bound for p alone does not pay it.

## MFC5. Even uniformly bounded line-space densities do not settle it

Restrict by any fixed path weight W<=1_{sup_[s,T]|V|<=B}, and take a>B.
Every retained path has Y_t=X_t-a t strictly decreasing, with speed
between a-B and a+B. Its inverse hitting time tau_b is well-defined
for b between its endpoint values. The line marginal density is exactly

    p_W(a,b)=E[W 1_{b between Y_T and Y_s}/(a-V_(tau_b))],
    0<=p_W(a,b)<=E[W]/(a-B).                          (MFC5.1)

The associated conditional time kernel is the normalized weighted law of
tau_b. This kernel is still the unpaid object. The use of W here is only
pathwise coarea, so W may be future dependent. No original jump intensity
is substituted for the intensity of this adaptively evolved hitting time.

For an elementary warning, let X_t=e^t Z on [0,1], where Z is supported
on [1,2] with a singular nonatomic law. Its spacetime occupation is
singular. Nevertheless for EVERY deterministic absolutely continuous g,

    P(e^t Z=g'(t))=0 for a.e. t,

so MFC2's coarea conclusion holds for X-g. It also has bounded velocity
and the bounds (MFC5.1) at all large slopes. This is not an admissible
stable law: V_t=e^t Z has a nonzero continuous finite-variation drift
and no stable jump source. It diagnoses the inversion step only. The
strong past-known-frame property excludes this particular model by
choosing g_t=e^t Z known initially; hence the full source information
must not be replaced by deterministic-frame statements alone.

## MFC6. Tests against actual KES and HLP laws

KES constructs singular spatial marginals at one prescribed focus T while
retaining actual stable characteristics. MFC applies to these laws: no
fixed-slope time-erased density theorem can by itself rule out their
endpoint singularity. A one-time slice is discarded by time erasure.
The KPD/HLP focal laws have ordinary spatial occupation densities off
the focus, so they do not refute the still-open joint-AC conclusion.

HLP provides an actual law with no open Lp occupation patch for every
p above its explicit finite threshold p_*>2, while retaining global Lq
for q<2. Therefore any proposed line-time estimate which, via the exact
shear (MFC4.1), would imply arbitrarily high local Lp occupation is false
for general actual stable laws. HLP does not disprove mere conditional
L1 absolute continuity of k, nor the local-L2 RLD threshold.

Sources inspected locally for this test:
- counter_no_high_lp_patch.md, blob
  448a25a6f758a90e2b65e20e5d66d95ed338e542, especially HLP1, HLP4 and HLP7--8;
- the previously inspected KES source, with its explicit endpoint-only
  limitation and preterminal independent-velocity smoothing, local blob
  039edf88715f786e94f586b1f09be4eb864b8297.

The next executable obligation is now exact: control the conditional
hitting-time kernel k for a positive-measure family of lines, or control
the distinguished zero-level trace for independent opposite paths. The
new source non-tangency and all the line-space density bounds above do
not supply that control on their own.
