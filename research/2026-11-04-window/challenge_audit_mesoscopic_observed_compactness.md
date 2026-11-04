# Independent audit of mesoscopic observed spatial compactness

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Source: `regularization_mesoscopic_observed_spatial_compactness.md` (MOC),
frozen blob `144d4dfa77570745e19fa5cde302164c9e5f5119`.

Verdict: **NO_GAP_FOUND in MOC's stated auxiliary scope.** A minor
deterministic-versus-random initial-source scope issue was repaired by
explicit disintegration and joint concavity of overlap before this hash
was frozen. The result is about Gaussian-observed spatial occupation,
not the unobserved occupation of a general bounded-jump process.

## 1. The observation is at the physical source time

I reread BMK (`../2026-11-03-evening/comm_bounded_jump_mesoscopic_krylov.md`,
blob `d9479933fac674a83de5cc395096947959744770`). Its characteristic
covariance integrates \((-rI,I)^T(-rI,I)\) over \([t,t+h]\).
Applying the source-time map \((Y,V)\mapsto(Y+tV,V)\) turns the vector
at age \(r\) into \((-(r-t)I,I)\). This gives exactly MOC2, including
the NEGATIVE cross block. The map has determinant one, so BMK's full
phase \(L^p\) norm passes without a factor. The spatial marginal is
therefore \(X_t+N(0,2a_*h^3I/3)\); no outgoing \(hV_t\) shear remains.

Applying BMK on \([0,1+h]\) with observation age
\(h=c_*\varepsilon^2\) gives the asserted uniform spacetime \(L^p\)
bound. Extending the process after time one does not change the supplied
source law on \([0,1]\). Additional Gaussian convolution cannot increase
the \(L^p\) norm.

## 2. Exact forward equation and stronger current estimates

The ordinary compensated Taylor identity for
\(p_Q(z-Z_t)\) gives the matrix current with weight \(1-\theta\).
Its integral is \(1/2\), so the total matrix mass is \(E A_t\), as
claimed. The transport commutator is
\((v-V_t)\cdot\nabla_xp_Q\), hence the horizontal source has the
positive sign \(\nabla_x\cdot B\).

Direct inversion of the two-by-two covariance blocks gives
\((0,w)^TQ_h^{-1}(0,w)=2|w|^2/(a_*h)\). Thus the shift in the chord
kernel has uniformly bounded Gaussian length when \(|w|\le\varepsilon\)
and \(h\ge c_*\varepsilon^2\). Completing the square proves its
domination by a structural multiple of the Gaussian with covariance
\(2Q_h\). Integrating the conditional covariance bound before taking
expectations yields \(0\le G\le C\bar\rho I\).

Likewise, the velocity block of \(Q_h\) is \(2a_*hI\). The Gaussian
coordinate inequality gives \(|q_v|p_{Q_h}(q)\le C\sqrt h,p_{2Q_h}(q)\),
even with the nonzero cross covariance. Therefore
\(\|B\|_{L^p}\le C\sqrt h\). This is the strong \(L^p\) smallness
needed by the averaging argument, rather than only a weighted action
bound. All statements are on the original supplied law.

## 3. Strong spatial compactness

After a smooth compact localization, the product rule expresses the
equation as finitely many velocity derivatives of bounded compact
measures, plus \(\nabla_x\cdot(\chi B)\) whose data tend to zero in
\(L^p\). The remaining cutoff-current term also tends to zero locally.
The density itself is uniformly \(L^p\).

The measure-source reduction in TSCM applies to the first family. In
\((t,x)\) dimension \(d+1\), its inverse-divergence kernels have
singularity \(|(t,x)|^{-d}\), and hence belong to \(L^r\) for
\(1<r<1+1/d\). The tensor velocity Bessel kernel gives compact
\(L^r\) data with only finitely many additional velocity derivatives.
The second family already has strongly compact data in every local
\(L^r\) with \(r<p\). Thus the full spatial-derivative form of
Perthame--Souganidis Theorem 2, with its time-derivative remark, applies
to the combined equation. This is the same primary-source interface
independently checked in the ASC/TSCM audits.

Uniform second moments remove velocity and spatial cutoffs; time strips
cost their lengths. Local strong convergence therefore gives total
variation convergence of the observed spatial occupation, with its full
unit mass retained. No claim of strong compactness of phase densities
or unobserved spatial laws is inserted.

## 4. Identification and the risk floor

The martingale brackets have uniformly Lipschitz primitives, and the
velocity jumps vanish. Bounded covariance and fourth moments give the
uniform integrability needed to pass the linear and quadratic
martingale identities. The limiting continuous martingale has the
same elliptic bracket bounds; exact \(X'=V\) survives. The observation
noise tends to zero, so its weak spatial limit is the occupation of
that same actual kinetic diffusion.

UDR's total-variation compact local class and positive minimum overlap
then give the floor against arbitrary changing Borel decoders. If the
initial point is random in the compact set, disintegrate the actual law
with respect to that initial point. Conditional laws retain the same
martingale and covariance bounds. For any two mixtures, joint
concavity of \(\int\min(m_0,m_1)\) bounds their overlap below by the
average of the deterministic-start pair overlaps. Hence the same
constant works for the compact initial distributions admitted by MOC.

## 5. One-sided envelope fidelity and its limitation

I also read OEG's ordered-envelope and common-decoder construction.
For the UNCUT envelopes at fixed velocity, adding \(\alpha b|x|^2\)
makes the high envelope convex, while subtracting it makes the low
envelope concave. Jensen gives the two displayed spatial observation
inequalities with the favorable directions. The common velocity
average must be taken before observing position; this avoids the
larger velocity penalty in a full phase observation.

Restoring clipping costs the old and observed polynomial range
overshoots. The same moment bounds pay them, and the raw observation
debit is \(\alpha b E|\eta|^2\). Dividing by the ordered gap
\(\delta\sim\alpha D_b\) gives \(bE|\eta|^2/D_b\). At MOC's
scale this is \(C b\varepsilon^6/D_b\). The auxiliary far cutoffs
are removed using their vanishing Gaussian tails, not by claiming
that cutoffs preserve global semiconvexity.

MOC consequently removes an inner-clock onset issue for the observed
route. It does not remove the displayed observation debit or the
large-tail suppression cost. Its final scale comparison retains both,
and the exact repository target remains unresolved.
