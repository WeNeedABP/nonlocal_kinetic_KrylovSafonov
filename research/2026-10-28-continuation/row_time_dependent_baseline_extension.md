# The row-window theorem permits an arbitrary deterministic time-dependent baseline

Date: 2026-10-28. Author: `/root/row_budget`.
Status: complete extension candidate; separate audit requested. This note
does not alter the frozen time-independent RSH proof and does not resolve
the unrestricted target.

## RTB1. Statement

In RSH1 replace a(w) by a(t,w), an arbitrary deterministic jointly Borel
function of physical time and increment, even in w and between lambda
and Lambda. Keep it independent of x,v. Replace the extra hypothesis by

    sup_(r>0) integral_(r<|w|<exp(L_*)r)
             |k(t,x,v,w)-a(t,w)|^2 dmu_log(w)<=B       (RTB1.1)

at almost every equation base. Then the same Holder conclusion holds,
with L_*,alpha_*,C_* depending only on d,s,lambda,Lambda,B. In particular
no time modulus or variation norm of a is an added parameter.

The proof uses EAD's explicitly time-dependent increment factor. The
new point is to retain the deterministic baseline in a time-relaxed
form and prove that its barycenter stays deterministic; simply taking
a weak limit of state-dependent controls would not prove this.

## RTB2. Relaxed pair controls preserve a deterministic baseline

Use the same compact metrizable control space U as RWC2. Suppose
deterministic measurable a_n:[0,T]->U and predictable k_n(t)->U obey
RWC1.1 with L_n->infinity. Retain the random pair-control measure

    eta_n(dt,da,dk)=dt delta_(a_n(t),k_n(t))(da,dk)

jointly with the tagged phase path. The first pair coordinate has
DETERMINISTIC time occupation

    lambda_n(dt,da)=dt delta_(a_n(t))(da).

Compactness of measures with time marginal dt gives a deterministic
subsequence lambda_n->lambda, where lambda(dt,da)=dt mu_t(da).
Take a further joint subsequence for the actual paths and eta_n. The
pushforward map forgetting k is continuous on this compact measure
space, so the limit eta has first marginal lambda almost surely.
This is a pathwise equality of measures, not only equality in expectation.

Disintegrate eta(dt,da,dk)=dt q_t(da,dk), predictably as in MRP4. Its
a-marginal equals the deterministic mu_t for almost every t, almost
surely. Define

    a_bar(t,w)=integral a(w) mu_t(da),
    k_bar(t,w)=integral k(w) q_t(da,dk).

The first is deterministic in physical time; the second is predictable
and may retain the full past. Both have jointly measurable increment
representatives, are even, and obey the exact stable interval.

For each compact annulus A_R, the pair functional

    F_R(a,k)=integral_(A_R)|k-a|^2 dmu_log

is lower semicontinuous by RWC2. Once L_n>2 log R, eta_n is supported
on F_R<=B. Closed-set Portmanteau, followed by a countable exhaustion
R->infinity, yields

    integral |k-a|^2 dmu_log<=B
                                   for eta-a.e. pair control.

Jensen at fixed (t,omega), using the actual joint q_t rather than an
independence assumption, now proves

    integral |k_bar(t,w)-a_bar(t,w)|^2 dmu_log(w)<=B.   (RTB2.1)

Indeed a_bar is also the q_t-average of a because the first marginal
is mu_t. Correlations between a and k inside q_t cause no loss. For
fixed finite L, apply the same argument on every rationally translated
log-window of length L; this is the version used inside ROR.

The smooth-test actual martingale passage uses only the k-coordinate
and is exactly RWC4. Thus the time-relaxed baseline construction neither
changes the actual law nor adds a velocity drift or Brownian covariance.

## RTB3. Global-budget rigidity permits a(t,w)

Assume the global counterpart of RTB1.1 along an actual law. In EAD take
the one-dimensional factor b=1, c(t,w)=a(t,w). EAD/THF explicitly permits
arbitrary measurable physical-time dependence of this increment factor;
its entropy proof introduces no derivative of a. The factor norm is at
most Lambda and the actual remainder budget is at most C T B.

Under a deterministic restart s and kinetic dilation r the baseline
becomes a(s+r^sigma t,rw), still deterministic and obeying the same
global logarithmic square budget. Thus all uniform conditional entropy,
occupation and communication steps of RGL2--4 remain valid. The all-time
label is again impossible. No continuity or BV-in-time representative of
a has been used.

## RTB4. Actual finite interlacing with an inhomogeneous additive baseline

ROR's cutoff now sets k_n^delta(t,z,w)=a_n(t,w) below delta and keeps
the extended original coefficient above delta. The row budget decreases
pointwise in t. The additive small-jump noise is the process with
independent increments constructed from the deterministic intensity

    a_n(t,w)1_(|w|<delta) nu(dw)dt.

Here t denotes the ACTUAL elapsed clock after ROR's deterministic pullback:
for U_j(t,z)=u_n(-epsilon_j-t,z), the coefficient is
k_n(-epsilon_j-t,z,w), the baseline is a_n(-epsilon_j-t,w), the transport
is partial_t-v.grad_x, and the residual is -h_n(-epsilon_j-t,z).
The notation a_n(t,w) in this section abbreviates this pulled-back
deterministic baseline. The row constraint is unchanged at every good
time; no time derivative of a_n is taken.

It is independent of the finite proposal process. Symmetry gives zero
symmetric drift and the same moment bounds. It exists by compensated
Poisson integration of the small jumps, with the usual finite large
jump part; no continuity in t is needed.

On any deterministic interval [s,t] of positive length, the joint
integrated-velocity characteristic exponent is

    integral_s^t psi_r(eta-(t-r)xi)dr.

The baseline lower bound supplies, for almost every r,

    psi_r(q)>=c lambda |q|^sigma-C lambda delta^(-sigma).

Integration gives the same strictly coercive kinetic symbol as TBI/ROR4.
Hence every positive-age segment has a smooth full-phase density, even
though its time derivative need not be smooth. Conditioning on proposal
times and marks preserves independence of subsequent additive increments.
The acceptance maps remain piecewise fixed translations, so finite
interlacing again gives phase-spacetime absolute continuity and pays
every essential-source exceptional set. ROR needs only this ac fact,
not any uniform density bound as delta decreases.

All other ROR steps are unchanged: the function extensions, small-jump
generator error and martingale convergence use boundedness of a, not
its time regularity. Time shifts in the classical approximation and
kinetic blowups compose a with deterministic time/scale maps. The fixed-L
version of RTB2 retains the baseline and row constraint in the actual
sharp profile law.

## RTB5. Closing the theorem

Run RSH3 with the enlarged class (RTB1.1). For each failed fixed-L class,
STF uses the original classical inputs and produces sharp profiles.
RTB4 and ROR realize those profiles while keeping their time-dependent
row budgets. LSP removes one fixed testing channel j(w); subtract it
also from a_n(t,w), preserving every budget and lower bound lambda/2.

As alpha_n->0 and L_n->infinity, the joint pair-control limit RTB2 yields
one deterministic time-dependent baseline with the global budget and
one actual law. LSP gives its nontrivial immutable spatial tag. RTB3
excludes that tag. The contradiction proves RTB1 exactly as RSH5 proves
the time-independent statement.

## RTB6. Limits of this extension

The baseline may not depend on x,v in this argument. If it does, the
first pair-control marginal can become random and depend on the actual
phase history; its averaged baseline need not be a deterministic
increment factor. EAD's rank-one representation would then fail.
Treating such a random baseline as deterministic is not a valid extension.

The whole result is still a proper-class theorem with one uniform row
budget B on a sufficiently long logarithmic window. It supplies neither
a numerical length threshold nor an estimate for arbitrary coefficients.

Sources: row_sliding_window_holder_theorem.md (RSH),
row_window_relaxed_control_compactness.md (RWC),
row_original_classical_martingale_realization.md (ROR),
row_global_budget_label_rigidity.md (RGL),
truncated_baseline_interlacing_density.md (TBI), and
research/2026-10-28-window/entropy_approximation_square_dini.md (EAD).
