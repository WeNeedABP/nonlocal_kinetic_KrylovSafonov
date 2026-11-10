# Independent audit of the constant-reset normal-moment gate

Date: 2026-11-10 UTC. Reviewer: `/root/old_prior_current`.
Verdict: **NO_GAP_FOUND** in RMG's stated auxiliary moment, renewal, and
obstruction scope. No full-target or strong-occupation conclusion is endorsed.

Frozen source read completely:
`../notes/constant_reset_normal_moment_and_occupation_domination_gate.md`,
blob `5188621b5668cbe3586ba082c7e684e6802cf3b1`.

The complete frozen FGT input was already reconstructed while deriving ARH
and FCD. The reviewer separately read the full SNC source,
`../../2026-10-30-window/cutoff_source_equivalence_normal_current_countermodel.md`,
blob `863d8fbc9ef67d17ea20fec401d84488979db066`, and the full CDO statement
and proof,
`../../2026-10-28-continuation/source_curve_diffuse_occupation_entropy.md`,
blob `439209e294ce370fee26fb223ebd950653583ec0`.
CDO's inherited target-avoidance theorem is retained as its cited input;
this review does not reconstruct the entire earlier CHX/MFC chain.

## 1. Primary theorem interface checked independently

The reviewer reopened the primary manuscript of De Philippis--Rindler,
*On the structure of A-free measures and applications*,
https://arxiv.org/pdf/1601.06543 , version v2. The exact statements of
Corollaries 1.12 and 1.13, their proofs on printed page 15, and Remark 1.3
were inspected.

For a matrix measure in spacetime dimension \(d+1\), the row-divergence
symbol is \(M\mapsto2\pi iM\xi\). Its wave cone is the rank-deficient
matrices. A measure-valued right side is allowed by Remark 1.3, so a finite
drift source does not require divergence to be zero. Corollary 1.12 requires
the common positive measure to be absolutely continuous with respect to
**each** independent current mass. Knowing that each current mass is merely
a submeasure of the proposed common measure reverses that requirement and
does not suffice.

The reviewer also reopened Serre,
*Compensated integrability. Applications to the Vlasov--Poisson equation
and other models in mathematical physics*,
https://arxiv.org/pdf/1803.02641 , version v3. Theorem 2.2 and its adjacent
measure-valued extension on printed page 6 agree with the determinant-gain
scope cited in RMG. Neither external theorem contains a lower bound for a
conditional velocity covariance. They are external proved inputs here,
not theorems reproved by this audit.

## 2. The actual unweighted moment matrix and its divergence

Use FGT with its stated full-bracket/moment choice, in particular the
\(M>d+2\) regime when importing its Section 7. Then
\(\mathbb E\int(1+|V|^2)dt<\infty\), and its FULL compensated
velocity drift \(B\) is age integrable. Compensation of large jumps is
included; the bounded small-mark drift alone would not be the right input.

For a compact spacetime test \(\psi\), the product rule gives
\[
 \mathbb E[V_j\psi]_{\rm endpoints}
 =\mathbb E\int V_j(\partial_t+V\cdot\nabla_x)\psi\,dt
        +\mathbb E\int\psi B_j\,dt.
\]
Velocity localization is removed using the finite second moment, full bracket,
and integrated drift. The spatial coordinate is continuous, so no spatial
jump product is missing. Thus, on the interior time interval, the momentum
row divergence is \(+\pi_{t,x}(B_jM)\), with the sign in RMG2. The mass
row divergence is zero. If the matrix is extended through the time endpoints,
the true initial and terminal moment measures must be added; RMG works with
interior compact cutoffs, so it does not omit an endpoint in the stated use.

The matrix is positive semidefinite and finite. Its time-time entry is the
full spatial occupation \(m\); its trace is
\((1+\int|v|^2\rho_z(dv))m\). Hence its matrix total variation and \(m\)
have the same null sets, including on their singular parts. The rank theorem
therefore applies to the polar \(\int(1,v)\otimes(1,v)\rho_z(dv)\)
at \(m\)-singular-almost every point. Positivity converts a nonzero null
vector into
\(a+\beta\cdot v=0\), \(\rho_z\)-almost surely. The component
\(\beta\) cannot vanish because the first moment-matrix entry is one.
RMG3--4 and the monokinetic conclusion in one spatial dimension follow.

This argument does not provide a trace of the measurable hyperplane field
at a receiving source or a stopping time. RMG correctly leaves that distinct
obligation open.

## 3. Full-rank birth matrix and actual renewal

The constant reset has source \(a m\otimes r_h\). Its moment matrix is
the fixed positive definite matrix \(aH_h\) times \(m\). If that
matrix measure itself had measure-valued row divergence, the rank theorem
would eliminate the singular part of \(m\). RMG states this as a
sufficient extra premise, not as a consequence of the source equation.
Differentiating a moment source is not licensed by its finite mass.

Removing the actual marked constant reset gives the killed transition
\(P^0_{s,t}=e^{-a(t-s)}P^{\rm res}_{s,t}\). Its last-reset formula
uses the full original marginal \(m_s\) as its incoming source, and the
no-future-reset transition after its last birth. This gives RMG6 with both
physical time arguments retained. The family \(P^{\rm res}\) includes
all other transformed jumps and drift; no free-flight replacement occurs.

The defect in RMG7 is exactly the probability of zero resets in the last
length-\(h\) interval, namely \(e^{-ah}\) times the conserved cohort
mass. Thinning marks to a fixed receiver cone gives the exact rate
\(ap_C\). A cone mark at birth does not ensure a cone endpoint after
the intervening residual evolution or later resets. Thus neither formula
has been converted into the reverse domination required by Corollary 1.12.

## 4. Seeded age average and its weak limit

The seed in RMG8 is \(e^{-t/h}\mu_0P_{0,t}=e^{-t/h}\mu_t\).
Differentiating the full descendants gives RMG9, with source
\((m_t\otimes r_h)/h\) and death \(-N_h/h\). The source rate \(a\)
has been canceled by the chosen normalization; it is not an additional
factor in RMG9. Conservation of total and individual tag masses follows
either from this formula or from integration of its exponential age weights.

The weak limit as \(h\downarrow0\) is valid for bounded continuous
spacetime/velocity tests. One can justify the stated right-continuity step
without assuming spatial continuity of the rough transition kernel. Represent
the source integral as the expected sum over actual rate-\(a\) marked
receivers, divided by \(a\), followed by their genuine full continuation.
At each actual receiver the path is right continuous. The number of such
receivers on a finite interval has finite mean, so bounded-test dominated
convergence applies to their normalized exponential forward age averages.
The seed has time-integrated mass at most \(h\), and the final-time
boundary strip vanishes. This gives the claimed spacetime weak limit
\(m\otimes r_h\). It is an integrated source argument, not a uniform
pointwise strong-Feller assertion.

Unbounded moment tests require the separate integrability stated in RMG.
At each fixed \(h\), a moment matrix may be normal, but its source/death
row measures have the explicit inverse-age factor \(1/h\). No uniform
normal-current estimate or strong source limit follows from RMG9. The
singular polar of each approximating measure can therefore remain rank
deficient while the weak limiting source polar has full rank.

## 5. The auxiliary source countermodel and finite-count test

SNC's reset-from-origin return time is exactly
\((1+\sqrt2)|v|\). For \(v>0\), the first acceleration \(-1\)
lasts \(v(1+1/\sqrt2)\), ending at
\((x,v)=(v^2/4,-v/\sqrt2)\) on the switching parabola. Acceleration
\(+1\) for a further \(v/\sqrt2\) ends at the origin. Negative
velocities are obtained by reflection. This checks the actual dynamics used
by RMG's repeated-reset argument.

For any prescribed finite reset number, choose separated small reset-time
windows before \(t/2\), require exactly one mark in each and none elsewhere,
and restrict each Gaussian receiving speed so its return time is shorter
than the following gap. The Poisson and Gaussian conditions all have positive
probability. Induction returns the process to the origin after every reset,
so the exactly-that-count subpopulation has a spatial atom at time \(t\).
The same construction works on a positive time interval. Hence finite reset
count alone does not purify this auxiliary source law.

The original SNC proof also verifies source-base equivalence and zero born
initial data. The bounded deterministic acceleration and finite activity
exclude the full stable zero-drift target class. RMG retains this exclusion;
it does not assert a counterexample to the native problem.

## 6. Curve diffuseness does not remove the stated gate

The complete CDO source distinguishes diffuseness on sigma-finite
\(\mathcal H^1\) sets from spacetime Lebesgue absolute continuity. Its
finite-length extraction argument selects a countable union of fixed path
graphs covering maximal \(\mathcal H^1\)-mass, then uses its inherited
nonresidence theorem on those deterministic graphs. The same statement
applies after an absolutely continuous finite-horizon change of path law.
Neither CDO nor the matrix rank theorem implies that the arbitrary singular
carrier arising in RMG is sigma-finite for \(\mathcal H^1\). Thus the
proposed combination does not close the gap.

The audit endorses precisely RMG's final alternatives: a genuine common
measure dominated in the required direction by independent actual directional
current masses, a usable native exclusion of the arbitrary conditional
hyperplane, or a new normality/source trace estimate. None is supplied by
the reviewed renewal identities or moment bounds.
