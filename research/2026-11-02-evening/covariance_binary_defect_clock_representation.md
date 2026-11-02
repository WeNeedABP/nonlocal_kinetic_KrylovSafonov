# The binary entropy defect has an actual clock and a legal born-path representation

Date: 2 November 2026. Author: `/root/covariance_tests`, with an independent
parallel reconstruction of the main risk identity communicated by `/root`.
Status: complete auxiliary candidate; independent audit requested.
This does not give a positive structural information loss or solve the target.

Dependencies:

- BEM, `physical_binary_entropy_defect_measure.md`, frozen
  `7b933e227ccab023df16d8301cfc352ebfca9349`.
- EPM, `physical_exact_profile_extreme_selection.md`, frozen
  `2fd20078ff6731c29ad0317dff66f41bcafe94cc`.

The first clock and risk identities need BEM's actual common evolution. The
born-path assertion additionally uses EPM's actual-stopping-time conditional
future property, including its independent initial randomization extension.
No ordinary Borel posterior value is assigned at a new source phase point.

## BQC1. Scope and the raw future filtration

Use one actual conservative cadlag kinetic phase law Z on [0,T], its permanent
initial binary label I, and a complete RIGHT-CONTINUOUS forward filtration F.
It retains the controlled martingale problem, the exact profile martingale
when used, and EPM's future-independence conclusions. Usual forward augmentation
is allowed only insofar as it preserves these stated martingales and properties.

Put

    G_t=sigma(Z_r:t<=r<=T), completed,
    B_t=E[I|G_t]=b_t(Z_t),
    H(t)=E B_t^2,       L=H(0)-H(T).

The equality with the state posterior is EPM's actual common-future property.
Do NOT insert the initial label into G_t. Physical time increases while G_t
decreases. The values B_t here are the ACTUAL state posteriors at deterministic
times, including t=0 and t=T.

Cadlag phase paths imply the exact sigma-field relation

    G_t=join_(s>t) G_s,       0<=t<T,                 (BQC1.1)

up to completion: the strictly future path recovers Z_t by right continuity.
Conditional expectation convergence therefore gives

    B_s -> B_t in L2 as s decreases to t,
    H(s)->H(t) from the physical right.              (BQC1.2)

H is nonincreasing and right-continuous. It has at most countably many jump
times. This right-continuity fact is needed; a reverse usual completion alone
would not justify preserving arbitrary deterministic endpoint values.

## BQC2. Canonical physical-right posterior and reverse martingale

The bounded reverse martingale on a countable dense time set has both
one-sided limits almost surely. One way to see this is to apply the ordinary
bounded-martingale upcrossing bound to every finite reversed time partition;
its uniform bound excludes infinitely many crossings of any rational interval.
Define

    Bbar_t=lim_(s down to t, s dense) B_s   for t<T,
    Bbar_T=B_T.

The usual right-limit construction is cadlag in PHYSICAL time and takes
values in [0,1]. BQC1.2 shows Bbar_t=B_t almost surely at EVERY deterministic
t, not merely at almost every time. For each t<T the defining sequence is
F_s-measurable, and right continuity of F gives Bbar_t in F_t. Thus Bbar is
forward adapted and cadlag. At T its actual state posterior is retained.
This does NOT assert that Bbar is a forward semimartingale.

For the reverse-time construction put r=T-t and let the raw increasing
filtration be Fbar_r=G_(T-r). By BQC1.1 it is left-continuous in the sense of
joins. Let Hbar_r be its completed right-continuous hull. Then

    Hbar_(r-)=Fbar_r=G_(T-r),       0<r<=T.          (BQC2.1)

Indeed every Hbar_s with s<r lies in Fbar_r, while the union of Fbar_s over
s<r is Fbar_r. The bounded cadlag martingale for Hbar is

    Y_r=E[I|Hbar_r]=Bbar_((T-r)-),   0<=r<T,
    Y_T=Bbar_0.

It has no jump at reverse time T, because Bbar is right-continuous at physical
zero. At reverse time zero, Y_0=Bbar_(T-) may differ from the ACTUAL B_T.
Retain this difference as follows: extend r to [-1,T], set Y_r=B_T and
Hbar_r=G_T for -1<=r<0, and at r=0 use the preceding Hbar_0 and Y_0.
Since E[Y_0|G_T]=B_T, the extended process is still a bounded cadlag
martingale. Its jump at r=0 accounts exactly for a possible physical terminal
information loss. The extension adds no physical dynamics.

## BQC3. A forward-adapted increasing clock, including the terminal atom

Let A_r=[Y]_r, with A_(-1)=0, be the OPTIONAL quadratic variation of this
extended reverse martingale. Define on physical time

    Q_t=A_T-A_((T-t)-),       0<=t<=T.              (BQC3.1)

Here A_(0-)=0 and the reverse terminal jump at T is zero. Consequently Q_0=0,
Q is nonnegative, increasing and cadlag, and

    Delta Q_t=(Bbar_t-Bbar_(t-))^2,    0<t<=T.     (BQC3.2)

In particular its terminal atom is (B_T-Bbar_(T-))^2. Continuous reverse
quadratic variation is reflected into the continuous part of Q. No assertion
that all its jumps coincide with physical velocity jumps is made.

The clock Q is FORWARD adapted. This needs a proof because its displayed
reverse formula alone does not establish adaptation. Choose a dense deterministic
set of continuity points of H. At such a time t, approximate [0,t] by deterministic
partitions with all interior nodes in that good set. Reflection turns their
sums of squared Bbar increments into ordinary realized quadratic-variation
sums of Y; at good nodes the left and right reverse values agree almost surely.
Thus these prefix sums converge in probability to Q_t. Every prefix sum is
F_t-measurable, so Q_t is F_t-measurable. For any other t<T, approach from the
physical right by good times and use cadlag Q and F_(t+)=F_t. At T, use its
left limit and the explicitly retained squared terminal jump. This proves
adaptation at every time, without claiming forward predictability.

The complete good-partition sums on [0,T], with the ACTUAL B_T at their last
node, converge in probability to Q_T; the first reverse interval accounts for
the extra jump at r=0. BEM4's uniform second moment and its exact mean pass to
this limit, giving

    E Q_T=L,       E Q_T^2<=10 L.                  (BQC3.3)

The first convergence is in L1 because the sums are uniformly L2. Optional
square-martingale identities give the same mean directly. When L=0, Q vanishes
almost surely. In the sharp family, L<=C alpha, so its actual clock has small
mean and small squared moment.

## BQC4. Identification with BEM's positive full-phase defect

For a bounded smooth phase test phi(t,z), the BEM partition measure evaluates

    E sum_j phi(t_(j+1),Z_(t_(j+1)))
                         [B_(t_j)-B_(t_(j+1))]^2.        (BQC4.1)

In reverse coordinates, phi(T-r,Z_(T-r)) is bounded, left-continuous with
right limits, and adapted to the reverse filtration. It is therefore a
predictable reverse integrand. The LEFT endpoint of a reverse partition is
exactly the RIGHT endpoint in BQC4.1. Standard realized-bracket sums for this
predictable integrand converge in probability to its integral against [Y].
At the initial reverse jump r=0 the integrand is phi(T,Z_T), measurable even
before that jump. Thus the convention is the PHYSICAL POSTphase, including
simultaneous phase/posterior jumps and the terminal face.

The absolute value of BQC4.1's random sum is bounded by ||phi||infinity times
the realized bracket. The uniform L2 bound in BEM4 therefore makes the
convergence L1. Reflecting back and using BEM's unique limit gives

    D(dt,dz)=E[delta_(t,Z_t)(dz) dQ_t].             (BQC4.2)

This is a genuine actual-path clock representation, not only a distributional
identity. It neither evaluates an arbitrary representative b_t(z) at Q births
nor asserts a same-time outgoing posterior squared-difference density.
The temporal process Bbar, its quadratic variation and the actual postphase
are the defined objects.

The raw-future continuity also shows that D has NO initial-time atom at t=0:
Q_0=0. The possible terminal-time atom is retained exactly. BEM had allowed
both endpoint atoms before this stronger filtration argument; that allowance
was safe and is now sharpened under the present hypotheses.

## BQC5. Exact conditional risk and source representation

For every deterministic t, use BQC2.1 and the square-martingale identity of Y
between reverse time (T-t)- and T. Its initial sigma-field is the RAW G_t,
its initial value is B_t, and its bracket increment is Q_t. Hence

    E[(B_0-B_t)^2|G_t]=E[Q_t|G_t].                 (BQC5.1)

At t=T this includes the added reverse initial jump; at t=0 both sides vanish.
Because B_0=E[I|G_0], the residual I-B_0 is orthogonal to every G_0-measurable
variable. Conditional expansion of I-B_t=(I-B_0)+(B_0-B_t) therefore gives

    B_t(1-B_t)
       =E[B_0(1-B_0)+Q_t|G_t].                   (BQC5.2)

In particular, for every bounded Borel test f of the phase,

    r_t(f)=E[(B_0(1-B_0)+Q_t) f(Z_t)],
    r_t=b_t(1-b_t) mu_t.                           (BQC5.3)

This is exact and holds at the ACTUAL deterministic endpoints. It supplies
a direct source representation rather than appealing to uniqueness of an
inhomogeneous Borel forward equation. The initial term is the actual evolution
of r_0: with an actual conditional transition P_(0,t),

    E[B_0(1-B_0)f(Z_t)]=r_0 P_(0,t)f.

If I is determined by Z_0, then r_0=0 and

    E[Q_t|Z_t]=b_t(Z_t)(1-b_t(Z_t)).                (BQC5.4)

In general E[Q_t|Z_t]<=b_t(1-b_t)<=1/4. Thus the ordinary postbirth
occupation weighted by Q_t is absolutely continuous with respect to the
actual ordinary phase law, with density at most 1/4. This bound does not say
that the birth measure D itself is an ordinary-time density.

## BQC6. Actual inverse levels give a legal born-path kernel

Now use EPM's strong conditional-future property on this actual law. For
u>0 let tau_u be the first time Q_t>=u, capped at T, and retain the reached
flag J_u=1_{Q_T>=u}. Since Q is forward adapted, increasing and cadlag,
tau_u is a true stopping time; J_u is measurable at tau_u. The Stieltjes
inverse-level identity gives, pathwise, for nonnegative measurable F,

    int_(0,T] F(t,Z_[t,T]) dQ_t
       =int_0^infinity J_u F(tau_u,Z_[tau_u,T])du. (BQC6.1)

No pathwise derivative or continuity of Q is required; a whole level interval
at a jump is assigned to its actual postphase.

To obtain ONE actual sampling rule rather than an unrelated family of kernels,
adjoin an independent exponential variable E of density exp(-u) on u>0 to
the initial filtration. This honest independent enlargement preserves the
original martingales. Use tau=tau_E and the reached flag J=J_E. The weight
W=exp(E)J is measurable at tau and integrable, because

    E W=E Q_T=L.

EPM applies at this actual randomized stopping time, with the initial random
level included in its past. If K_(tau,Z_tau) is its actual conditional future
phase kernel, bounded past tests and then integrable truncation give

    E int_(0,T] F(t,Z_[t,T])dQ_t
       =int D(dt,dz) K_(t,z)F.                    (BQC6.2)

The weighted birth measure D is absolutely continuous with respect to the
unweighted birth measure of (tau,Z_tau). Thus K is already defined on every
source sector needed here; no arbitrary value at an unsupported phase point
is inserted. The kernel continues the ORIGINAL actual feedback dynamics and,
when assumed, the SAME exact profile martingale. These statements follow by
conditional optional sampling at tau and its honest weighted pasting, not by
postulating a universal right-process family.

Combining BQC5.3 with BQC6.2 gives the genuine source formula

    r_t(f)=r_0 P_(0,t)f
       +int_((0,t] x phase) K_(s,z)[f(Z_t)] D(ds,dz). (BQC6.3)

For s=t the born value is z itself, including any terminal defect atom.
All futures are the actual continuation of the SAME selected law. There is
no common-cemetery identification, law truncation, or hidden birth-state
extension in this formula.

## BQC7. What remains unresolved

The binary information defect now has an intrinsic actual clock, all true
endpoint conventions, a canonical postphase, and a legal born-path continuation.
Its total mass is still only the small quantity L<=C alpha in the sharp family.
Nothing here proves that stable velocity noise and kinetic transport force a
positive structural lower bound on that mass for the two opposite anchors.

The source clock can have continuous mass or jumps at continuous phase points;
it is adapted, not asserted predictable. The source posterior at such births
is not replaced by an arbitrary ordinary state version. The next executable
use is to combine the exact positive source formula with the full-floor spatial
predictor/current reduction, or a quantified common-time observation estimate,
while retaining the original lower stable row and true born-phase traces.

