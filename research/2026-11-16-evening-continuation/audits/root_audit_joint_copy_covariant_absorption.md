# Audit of the joint copy-velocity frame

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED at positive observation regularization and the stated
instantaneous-product scope. The unrestricted source is not closed.

Frozen source: JCF26 v1,
`../notes/fourier_joint_copy_velocity_frame_and_covariant_absorption.md`,
blob `64d15cf226b12ea10331715bfab5b208c74e2a50`.
The complete argument was read and its generators reconstructed.
Root identified the need to justify joint-copy matrix derivatives
before this draft; the author resolves it by an explicit independent
fixed observation mollifier rather than assuming joint relative scores.

## Exact augmented observable and derivatives

The pair `(S_tau, integral_0^tau r dS_r)` has the claimed
time-dependent jump map `(s,z)->(s+w,z+tau w)`. Its symmetric driving
row has no extra normalization drift. A physical velocity mark gives
the same feature rotation and observation translation. The recorded
feature is psi(V+S_tau), not psi(V+W_tau/tau), so the latter's
unaccounted differentiation is avoided.

The fixed independent Xi_delta contributes no time derivative.
Its positive relative derivative bounds pass directly to every
quadratic matrix form. SPD therefore supplies the stated global
first and second predictor derivatives at fixed delta. Positivity
of the moment matrix follows from full support of S_tau and strict
positivity of the observation density, since the trig functions
are linearly independent. Independence of S_tau and W_tau is never
claimed or used. The usual fixed cone proof applies to every value
of the augmented feature, so scalar Brier risk remains comparable.

## Signs, stationarity, and full-mark domination

The received loss is exactly the squared norm of the old error
minus Delta_cov W times the old feature. The physical law runs
backwards in tau and the independent copy forwards, giving the
opposite square signs in JCF4. Physical transport cancels the focal
observation derivative. The least-squares derivative in W vanishes.
For each fixed output and copy mark, Delta_cov W is symmetric;
the copy rate is independent of the latent sender. Its linear
term is therefore zero by CURRENT-predictor stationarity, even
though the copy velocity and position are correlated.

Peetre gives `g(v+w)/g(v)>=2^(-m/2)<w>^(-m)` at every sender
and mark. This proves JCF6 under the same actual law and predictor,
with the exact constant gamma=2^(m/2)A0/lambda. The full large
receiving tail remains in the comparison. A fixed structural
choice of A0 leaves the required part of the physical square.
No second feature reaction is used.

## Product current and live reward

Changing the product velocity integration variable while holding
the same joint copy fixed proves JCF8. Only eta is reweighted.
Its two relative derivatives give the risk-weighted first and
second covariant score bounds by the PCM stationarity argument.
Those constants are independent of delta and tau. Pairing the
ORIGINAL even row and paying the natural ground correction and
large marks leaves the quarter physical square in JCF10.
This is strictly a literal-product estimate at its own predictor.

For the live harmonic field the received error is
`Delta U Psi-Delta_cov W_U Psi`. Since |Psi|=1, its scalar
first-order U term cancels with the SAME natural harmonic
equation. This yields the exact JCF11 square without an extra
Gamma(U,psi). Copy absorption really does cost the additional
`2 gamma E_nu Gamma U`; the stated recent occupation bound
is inherited actual counted work and is not a newborn energy
trace. The one-color energy examples do not invalidate it.

## Limits and outstanding obligations

The unregularized matrix measures are dominated by the scalar
observation measure, which has a density from the marginal TBC
copy. Approximate identity convergence therefore gives matrix L1
convergence. Optimized risk is Lipschitz in those densities because
the admissible symmetric contractions have loss matrices bounded
by identity. This proves the stated risk limit alone. A complete
signed-current/source/refit limit is correctly left unproved.

No material gap was found in these assertions. The new frame
resolves the plain-copy rotation mismatch at the actual current
predictor. It does not establish the augmented same-prior refit,
the native order of face limits, or the sign of the old-parent
source. Those remain explicit mathematical obligations.
