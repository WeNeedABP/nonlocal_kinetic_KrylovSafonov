# Independent audit of the spacetime birth classifier and moving fine budget

Date: 2026-11-13 UTC. Reviewer: /root/current_bound.
Exact source reviewed: STB v2
8a30f8d9d82ae97508e65ba65730ba696582dc91,
notes/spacetime_birth_classifier_and_constant_moving_recent_fine_budget.md.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope**, with the
bounded-scale SAC extension and compact-coarse clock convention made
explicit below. No heterogeneous-current estimate or target resolution
is certified.

## 1. Same-law and temporal-modulus reconstruction

I reread the exact saved STE source
a1de247bcedcfc1a67087f94cacc7252ab3a76b2, especially STE1 and STE5,
and reconstructed the extension independently.

For equal velocities and delta=|dt|+|dx|<=1, the kinetic gauge satisfies
rho<=C(1+|v|)^(1/(1+sigma))delta^(1/(1+sigma)).
A fixed 1-Lipschitz range map preserves STE's estimate. For the
actual fixed Student receiver, its positive moment gives

 E(1+|v|)^(alpha/(1+sigma))
   =1+O(alpha),

because log(1+|v|)(1+|v|)^(alpha_0/(1+sigma)) is integrable after
choosing a fixed sufficiently small alpha_0. Both the geometric
constant raised to alpha and STE's prefactor are 1+O(alpha).
This proves STB6 with the sharp constant needed for logarithmic
level separation. A merely O(1) temporal constant would not suffice;
the source uses the sharper estimate correctly.

The decoder is the SAME original deterministic profile average.
The later source time is not included in the observation.

## 2. Actual conditional path moment and full tails

For 0<beta<min(1,sigma), I checked STB9 directly. Write R=<v>.
On 1<|w|<=|v|/2 the natural Student ratio is bounded, and beta<sigma
makes the integral uniformly finite. On |w|>|v|/2,

 R^m |w|^(-m)<=C,
 |w|^beta<=C(R^beta+|v+w|^beta).

After changing receiving variable to v+w, both integrals against
<v+w>^(-m) are finite for beta<sigma. This proves
int_large |w|^beta Q nu<=C R^beta, including all large receivers.

The small canonical drift is bounded because the original even q
multiplies an odd Student ratio of order |w|. The small martingale
has uniformly bounded square bracket on a fixed horizon. Doob L2,
then the beta power, controls its maximal beta moment. Since
beta<=1, the beta power of the sum of large jump magnitudes is at
most their beta-power sum. Compensation followed by Gronwall gives
the conditional estimate STB10. No physical coefficient derivative,
transition density, or uniqueness assertion is used.

At the true additive birth, the starting velocity is the parent
velocity plus lY. For l<=A, the ordinary parent beta moment and
Gamma's beta moment give a uniform C_A bound after birth averaging.
Thus the actual displacement of the spacetime observation from the
birth point has moment C_A(a^beta+tau^beta). The independent copy
has an even smaller tau^(beta(1+1/sigma)) contribution.
Integrating a against k_h gives h^beta. The exponential separation
error is summable precisely because gamma<min(1,eta).
There is no hidden lower bound on h or on kappa_l h.

## 3. Classifier measurability and latent birth time

STB7's two deterministic spacetime level sets are separated by
exp(-gamma z) once b0 is small and z0 is large. This follows by
comparing the high-low gap 1-2b0 alpha z with
(1+C alpha)exp(-gamma alpha z/(1+sigma)) on the fixed small
range alpha z<=c_f.

The nearest-set rule is Borel. Empty sets cause no problem because
a good parent point of a color itself proves its set nonempty.
The actual observation includes t=S+L-tau, since S is observed and
L,tau are deterministic. It does not include the later source
time. That source time and location are used only in the proof
that the observed spacetime point lies near the correct deterministic
set. There is no forbidden timestamp revelation.

## 4. The source-age integral really disappears before layer cake

The exact recent source law is

 nu_(l,h)(c)=e^(-c/h)mu_c
       +int_0^c h^(-1)e^(-a/h)B_l(c-a)P_(c-a,c)da.

The source B_l changes only velocity, retaining the parent's
original S, physical time, position and immutable bit. Conditional
on that true birth, the entire later continuation has mass one.
Therefore the bad-parent indicator is evaluated under the ONE
ordinary mu_(c-a), with no future likelihood or count attached.

At fixed z, write r=L-tau_z-a. Enlarging the nonnegative domain to
0<=r<=2L0 and a>=0 leaves a factor int_0^infinity k_h(a)da=1.
Only after this operation is z integrated. The remaining level
indicator is exactly 1_{D(r)>b0 alpha z} on the same ordinary
population, so ordinary layer cake pays it by

 (b0 alpha)^(-1)int E_mu_r D(r)dr<=C.

This remains true for an arbitrary measurable moving l_z,h_z family
in STB3. It does not require independence of source counts and
decoder error, or a pathwise Poisson envelope.

The seed is treated as the ordinary continued population mu_c,
with its factor e^(-c/h) discarded only for an upper estimate.
It is never identified with K_l^*mu_0.

## 5. Bounded source scales above one

The immutable fine estimate itself needs only the actual mild source
and the displayed bounded receiver moment. For STB's SAME F/U transfer,
SAC and PCB were originally written with l<=1. Their extension to
a fixed finite A is valid as follows.

With u=|w|/l and m=d+sigma,

 l^(-d-sigma)<w/l>^(-2m)<w>^m |w|^m
     <=C max(1,A)^m u^m<u>^(-m)<=C_A.

Thus one can decrease the constant marking prefactor c_* by a fixed
factor depending on A so that every original-even completion for
0<l<=A stays in the same reserved lower-row margin.
The physical law is unchanged; only the designation of its channel
uses a smaller rate. Its original/natural total even intensity is
at most C_A kappa_l, and the same normalized count, receiving-work
and final-count arguments give PCB21/SAC19 with constants C_A.
Since A is fixed in STB, this is exactly the stated scope.

For each fixed z, the horizon translation to c and restriction to
the common pre-reward strip preserve those nonnegative integrated
fidelity bounds. Integrating z costs C_A d_j M. This is not a
pointwise-in-c statement and does not improve instantaneous work.

## 6. Native limits and the signed-potential consequence

The fine classifier proof uses only nonnegative source integrals,
structural path moments, the original profile modulus, and ordinary
fidelity C(alpha+e_j). Its sole raw deficit error is e_j/alpha,
removed at fixed alpha. Fixing the whole deterministic positive-floor
family before that passage is the correct order.

I checked STB18 independently. On the fine physical strip,
|E|<=C epsilon/(1+z), while the coefficient-one factor is comparable
to 1+z. The weighted endpoint terms cost C epsilon; an extra
nonnegative clock of integral K costs C epsilon K; and

 int Gamma G |E|d tau<=C epsilon log(1+M).

The compact coarse interval retains RMC's GENERIC BOUNDED clock
after writing J_recent=J_instant+E'. Its explicit seed has integral
O(epsilon), and the genuine coarse E endpoint is nonpositive.
This is the compact-coarse convention inherited from RMC; a
separate arbitrary clock concentrated on the seed layer is not
being bounded merely from its total mass.

Hence choosing epsilon=M^(-q), q>0, pays the bare signed potential.
The already identified instantaneous work is
C alpha M^3/epsilon=C alpha M^(3+q), so r<1/(3+q) for
M=alpha^(-r) gives the asserted vanishing budget. This does not
pay an arbitrary source-posterior refit or the remaining upper
scale loss in LKB.

## 7. Audit boundary

STB establishes a constant logarithmic fine budget for the actual
moving recent family with exponentially shrinking source ages.
It is a substantive improvement over the count-envelope-only
fine interface. MCS and ROT remain valid probability estimates;
their stronger coupling work is unnecessary for this particular
decoder/source class.

I do not certify a signed heterogeneous current, a velocity
occupation theorem, an overlap lower bound, or the original
Hölder target. The complete actual source and any moving-parameter
current must still be retained.
