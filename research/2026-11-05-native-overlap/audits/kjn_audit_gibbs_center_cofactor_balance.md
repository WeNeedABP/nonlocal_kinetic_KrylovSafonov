# Independent audit of the Gaussian-center cofactor balance

Date: 2026-11-05. Auditor: /root/kjn_audit.
Verdict: **NO_GAP_FOUND in the stated smooth, finite-index exact identities
and their explicit conditional center-mass assertion.**
This is a written independent reconstruction, not a formal proof
certificate or a target resolution.

## Frozen inputs and review scope

The complete candidate read and reconstructed was
[receiving_geometry_gibbs_center_cofactor_balance.md](../notes/receiving_geometry_gibbs_center_cofactor_balance.md),
Git blob **0d16a2ed6474a7bb97a476bedd7ea19bf88a5cf1**.

The complete supporting sources read were:

- [GSP](../notes/receiving_geometry_gibbs_spacetime_pressure_ledger.md),
  blob **b674c48c4331bec15f12d402691763c778790ac4**, including its
  smooth finite-profile setup, original-row source convention, complete
  covariance equation, and essential-source trace qualification.
- [LJB](../../2026-11-02-window/current_legendre_jacobian_balance.md),
  blob **68b5987ca80d97481fdbbdb2e6ebe62a4d53c182**, in full, with
  particular attention to §§LJB1–2 and its explicit distinction between
  the actual transformed center drift and a prescribed center path.

The candidate needs the stated smooth profile on a compact velocity
support. The original row can remain measurable because the operations
below do not differentiate it. Every use of a signed receiving integral
retains its finiteness assumption. No claim is audited here for a rough
native limit, a prescribed minimum-started source trace, unbounded
center faces, or a uniform inverse-covariance bound.

Write \(a=2b/\theta\), \(\xi=v-\beta\),
\(J=\det\Sigma\), and \(K=\operatorname{cof}\Sigma=J\Sigma^{-1}\)
in this audit. This local notation \(K\) for the cofactor is distinct
from the convex velocity body in GCF §4.

## 1. Center differentiation and Piola

The logarithmic center derivative of the normalized conditional density
is exactly
\[
                 \partial_{c_i}\pi=a\xi_i\pi.
\]
Consequently
\[
 \partial_{c_i}\beta_j=a\Sigma_{ij},\qquad
 \partial_{c_i}\Sigma_{jk}=aC_{ijk},\qquad
 \partial_{c_i}\log\rho=a(\beta_i-c_i).
\]
These identities give all of GCF1, including the center derivative
of the soft height.

If
\[
 Z(c)=\int\chi(v)e^{-[h+b|v|^2]/\theta}e^{ac\cdot v}\,dv,
\]
then \(D_c^2\log Z=a^2\Sigma\). Thus \(\Sigma\) is a constant
multiple of a Hessian. The cofactor formula with alternating tensors
shows
\[
                         \partial_{c_i}K_{ij}=0.
\]
Indeed each differentiated Hessian factor introduces a third derivative
symmetric in the differentiating index and the factor's row index,
whereas the alternating tensor is antisymmetric in those indices.
Every term cancels. In \(d=1\), \(K=1\). Symmetry of the Hessian
also removes any possible row/column convention ambiguity in this
Piola formula.

This uses only smooth center differentiation of the compact Gibbs
integral; no kinetic equation is needed.

## 2. The signed conditional mean and the exact finite-center face

For a center-independent, integrable \(A(t,x,v)\), differentiation
acts only on \(\pi\). If \(f=E[A]\), then
\[
 \partial_{c_i}f=aE[\xi_i A],\qquad
 \partial_{c_i c_j}f
       =a^2 E[(\xi_i\xi_j-\Sigma_{ij})A].
\]
Contraction by \(\Sigma^{-1}\) yields
\[
 E[\omega A]
       =f-\frac1{2a^2}\Sigma^{-1}:D_c^2f,\qquad
 \omega=1+\frac d2-\frac12\xi^T\Sigma^{-1}\xi.
\]
Multiplication by \(J\), followed by Piola, gives
\[
 J E[\omega A]
       =J E[A]-\frac1{2a^2}\operatorname{div}_c(K\nabla_cf)
       =J E[A]-\frac1{2a}\operatorname{div}_c
                                     (K\operatorname{Cov}(v,A)).
\]
The signs and the two different powers of \(a\) agree with GCF4.

For a bounded smooth center domain \(\Omega\), the divergence theorem
therefore gives exactly GCF5, including its outward-normal sign.
There is no zero-face assertion. Even if \(A\) is uniformly bounded,
a bound for this face involving \(K\) or derivatives of \(f\) must be
established separately if one wants to use the positive mean alone.

There is also a direct check at the conditional-density level:
\[
 \operatorname{div}_c(K\xi\pi)
       =aJ(Q-d)\pi,\qquad Q=\xi^T\Sigma^{-1}\xi.
\]
This reproduces the pointwise identity in GCF §2 and rules out a
normalization or missing-\(\rho\) error.

### Source scope

The identity applies to the literal \(A=L_kh\), the exact
\(g=Th+L_kh\), and \(Th\), whenever the stated absolute receiving
integrals are finite. Differentiating \(E[A]\) in \(c\) does not
differentiate the source-dependent row.

An essential bound \(|g|\le s(t,x)\) gives the associated conditional
bound for almost every \((t,x)\), by Fubini in velocity. For example
\[
                 |E[\omega g]|\le(d+1)s(t,x)
\]
there, independently of the smallest covariance eigenvalue. It does
not create a bound along one prescribed source curve. A bounded-domain
spacetime integral is legitimate; an absolutely continuous family of
fixed smooth Gibbs trajectories also has the source convention
specified in GSP. GCF's reference to the original source conventions
does not erase this qualification.

Replacing \(E[\omega L_kh]\) by \(E[L_kh]\) plus a face does not make
the latter nonnegative. Increment evenness concerns marks from one
departure state, not symmetry between two source states.

## 3. Full reconstruction of the third-flux identity

With \(L_k=\partial_{x_k}\log\rho\) only in this paragraph, the
left side of GCF6 is
\[
       K_{ij}\partial_{x_k}C_{ijk}+K_{ij}C_{ijk}L_k.
\]
Use the fully symmetric third center derivative,
\(C_{ijk}=a^{-1}\partial_{c_i}\Sigma_{jk}\).
The first term becomes
\[
 \frac1a\partial_{c_i}
                (K_{ij}\partial_{x_k}\Sigma_{jk}),
\]
because \(\partial_{c_i}K_{ij}=0\). For the second term,
\[
\begin{split}
 \frac1a K_{ij}(\partial_{c_i}\Sigma_{jk})L_k
 &=\frac1a\partial_{c_i}(K_{ij}\Sigma_{jk}L_k)
        -\frac1aK_{ij}\Sigma_{jk}\partial_{c_i}L_k\\
 &=\frac1a\operatorname{div}_c(J\nabla_x\log\rho)
                         -J\operatorname{div}_x\beta.
\end{split}
\]
Here \(K_{ij}\Sigma_{jk}=J\delta_{ik}\) and
\(\partial_{c_k}\partial_{x_k}\log\rho
  =a\partial_{x_k}\beta_k\), with summed \(k\).
This establishes GCF6 with coefficient exactly one in its last term.

Multiplying GSP6 by \(J\) and inserting this identity gives
\[
 \partial_tJ+\operatorname{div}_x(J\beta)
 +\frac1a\operatorname{div}_c
       [K\operatorname{div}_x\Sigma+J\nabla_x\log\rho]
 =-\frac J\theta E[(Q-d)Th].
\]
Since
\[
 E[(Q-d)Th]=\frac1{a^2}\Sigma^{-1}:D_c^2 E[Th],
\]
the right side is
\[
 -\frac1{a^2\theta}\operatorname{div}_c(K\nabla_c E[Th])
 =-\frac1{a\theta}\operatorname{div}_c
                                  (K\operatorname{Cov}(v,Th)).
\]
The resulting total center flux is precisely \(J\mathcal A\) in
GCF8. This verifies the full assembly, including all signs and powers
of \(a,\theta,\rho\).

Independently, the first moment equation gives
\[
 D_\beta\beta=-\rho^{-1}\operatorname{div}_x(\rho\Sigma)
                          -\theta^{-1}\operatorname{Cov}(v,Th).
\]
Since \(D_c\beta=a\Sigma\), this yields
\(\mathcal A=-(D_c\beta)^{-1}D_\beta\beta\).
Thus the joint continuity equation also follows from the actual
change of variables \(u=\beta(t,x,c)\) in free transport.
It is not a statement about a Gibbs spatial flow with a fixed center.

For clarity, on fixed bounded smooth spatial and center domains
\(D,\Omega\), the classical integrated balance is
\[
\begin{split}
 \left[\int_{D\times\Omega}J\,dxdc\right]_{t_0}^{t_1}
 &=-\int_{t_0}^{t_1}\int_{\partial D\times\Omega}
                         J\beta\cdot n_x\,dS_xdc\,dt\\
 &\quad-\int_{t_0}^{t_1}\int_{D\times\partial\Omega}
                      J\mathcal A\cdot n_c\,dx\,dS_c\,dt.
\end{split}
\]
Cutoffs have the corresponding transport terms. A moving domain
additionally has its ordinary boundary-velocity term. GCF does not
remove any of these faces.

## 4. The center-mass assertion and its limitations

Under GCF §4's additional hypothesis that the prior is positive on
the interior of a compact convex velocity body with nonempty interior,
the log-Laplace function is strictly convex. Its gradient divided by
\(a\) is \(\beta\). For an interior target mean \(u\), the tilted
convex function \(\log Z(c)-ac\cdot u\) is coercive: a uniform positive
distance beyond \(u\) in every direction is available inside the
body, and a finite directional cover supplies a positive lower
prior-mass bound for the finitely many required velocity balls.
It therefore has a unique minimizer. The positive Hessian gives
local smooth invertibility, and strict convexity gives injectivity.
The conditional mean lies in the interior. These facts establish
the stated global diffeomorphism and then
\[
                \int_{\mathbb R^d}J\,dc=a^{-d}|\text{body}|.
\]

This is a zeroth-moment identity only. The candidate correctly retains
the separate quadratic growth of \(H\) in the center and makes no
deduction of a height moment or vanishing flux at infinity.
Its relative-height normalization is bounded by the source profile's
range, but differentiating the reference height along the actual
center drift indeed introduces the extra term
\(-\mathcal A\cdot\nabla_c H_{\rm prior}\).

## 5. Two further coefficient checks

For
\(\mathscr D_c=(2a^2)^{-1}\Sigma^{-1}:D_c^2\),
\[
 H_{cc}=2bI-\frac{4b^2}{\theta}\Sigma
\]
gives
\[
 \mathscr D_cH
      =\frac{\theta^2}{4b}\operatorname{tr}\Sigma^{-1}
                                      -\frac{\theta d}{2}.
\]
Thus the inverse-covariance diffusion cost in GCF11 is correct.

At the inverse mean center, define
\(\Phi=H-b|c-u|^2\). The identity \(H_c=2b(c-u)\) cancels
all inverse-map derivatives in \(\Phi_t,\Phi_x\), while
\(\Phi_u=2b(c-u)\). Moreover
\[
              H_{xc}=\Phi_{xu}(a\Sigma).
\]
Since
\(\operatorname{div}_x\beta=-(2b)^{-1}\operatorname{tr}H_{xc}\),
the soft transport identity gives exactly
\[
             (\partial_t+u\cdot\nabla_x)\Phi
                        =E[Th]-\Sigma:\Phi_{xu}.
\]
The covariance commutator in GCF12 is therefore present with the
stated negative sign. No matrix-transpose ambiguity changes its
contraction because \(\Sigma\) is symmetric.

## Verdict and precise remaining obligations

No correction to the frozen GCF candidate is required by this review.
The identities are sound under their stated smooth finite-profile
hypotheses. They add an exact conservative joint-center geometry and
a finite cofactor-weighted source-mean identity.

For a quantitative native application one must still pay the actual
center face, the transformed center drift or its equivalent flux,
and the original receiving collision mean. A prescribed source trace
still needs its own justification. Passing to a rough native limit
requires control of the inverse covariance and all relevant boundary
and endpoint terms. The center-mass formula does not furnish those
controls. The target remains unresolved.

