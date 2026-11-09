# Temporal Fisher identities and the fine-face calibration

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: TFC.
Status: **exact scalar identities and a pointwise obstruction; temporal gain open**.
Independent audit requested.

This continues GDT without discarding its favorable velocity Fisher term.
The mixed Fisher derivative does contain the desired spatial commutator.
It also contains effective-coefficient spatial derivatives and the positive
Hessian contribution of the negative spatial diffusion. Those terms have
not been paid. The calibration below excludes a uniform *instantaneous*
strict gain, including a positive average over fixed covariance amplitudes.
It does not exclude a gain that uses actual physical evolution.

## 1. Exact setting and notation

Work first in dimension one. Let physical time be s, let

\[
D_s=\partial_v-s\partial_y,\qquad E=\partial_y,
\qquad \partial_sD_s=-E.
\tag{TFC1}
\]

Assume a positive smooth probability density P satisfies, on an interval,

\[
\partial_sP=D_s^2(aP)-cE^2P+j,
\qquad c>0.
\tag{TFC2}
\]

For GDT, \(a=N/P-\theta\), and \(a\ge\lambda_* -\theta>0\).
The original row need only be measurable. Derivatives of a below are
derivatives of the positive-age Gaussian-convolved quotient, not assumed
derivatives of that original row. The exact equalities in Section 2 are
stated whenever their integrations by parts and time differentiation are
legal; for example, compact cutoffs and finite jump-radius truncations
followed by a limit with all displayed terms integrable suffice.
Section 3 records what can be retained without an unproved full-tail
absolute-integrability assertion.

Put f=log P, \(g_D=D_sf\), \(g_E=Ef\), and

\[
H_{DD}=D_s^2f,\quad H_{DE}=D_sEf,\quad H_{EE}=E^2f,
\qquad I_{AB}=\int P g_Ag_B\quad(A,B\in\{D,E\}).
\tag{TFC3}
\]

Define

\[
C_D=D_s^2a+(D_sa)g_D,\qquad
C_E=D_sEa+(Ea)g_D.
\tag{TFC4}
\]

All integrals are over full phase space. No boundary value is erased.

## 2. The temporal commutator, with every coefficient term

The exact identities are

\[
\begin{aligned}
I_{DD}'={}&-2I_{DE}
-2\int Pa H_{DD}^2-2\int PC_DH_{DD}
+2c\int P H_{DE}^2+\mathcal J_{DD},\\
I_{DE}'={}&-I_{EE}
-2\int Pa H_{DD}H_{DE}
-\int P(C_DH_{DE}+C_EH_{DD})
+2c\int P H_{DE}H_{EE}+\mathcal J_{DE},\\
I_{EE}'={}&-2\int Pa H_{DE}^2-2\int PC_EH_{DE}
+2c\int P H_{EE}^2+\mathcal J_{EE},
\end{aligned}
\tag{TFC5}
\]
where

\[
\mathcal J_{AB}=\int j(-2H_{AB}-g_Ag_B).
\tag{TFC6}
\]

In particular the term \(-I_{EE}\) in the middle line is genuine.
It comes from the exact time derivative of the velocity direction.
The positive \(2c\int P H_{EE}^2\) in the last line is equally genuine.

Here is a direct derivation that also fixes all signs. For fixed
constant directions A,B, the first variation of \(I_{AB}\) is

\[
\delta I_{AB}=\int(-2f_{AB}-f_Af_B)\,\delta P.
\tag{TFC7}
\]

Applying this to \(D^2(aP)\), and integrating first in A and B and then
once in D, gives

\[
-2\int Pa f_{AD}f_{BD}
-\int P\{(D\partial_Aa+(\partial_Aa)f_D)f_{BD}
 +(D\partial_Ba+(\partial_Ba)f_D)f_{AD}\}.
\tag{TFC8}
\]

The coefficient \(-c\) in the E direction is constant, so its
contribution is \(+2c\int P f_{AE}f_{BE}\). Finally, differentiation of
the moving directions gives \(-2I_{DE}\), \(-I_{EE}\), and zero.
These are TFC5.

The same variational step for the actual density exponent p in (1,2)
is

\[
\delta\!\left(\int P^p f_Af_B\right)
=\int P^{p-1}(-2f_{AB}-p f_Af_B)\,\delta P.
\tag{TFC9}
\]

Thus TFC5 is a Shannon-level identity, not an assertion that the p>1
weighted Fisher hierarchy has identical coefficients. Any use for GDT's
Lp iteration must keep the additional p-dependent terms from TFC9.

The corresponding test in the original pure-vertical Gaussian geometry
has the mixed term \(-2\beta ED_sP\) in place of \(-cE^2P\). Its
contribution to \(I_{DD}'\) is

\[
+4\beta\int P H_{DD}H_{DE}.
\tag{TFC10}
\]

Completing it against a fixed fraction of
\(-2\int PaH_{DD}^2\) leaves a positive multiple of
\(\beta^2\int PH_{DE}^2/\inf a\). This is a genuine derivative of the
mixed covariance; it is not removed by calling the observation vertical.

## 3. A safe full-tail statement for positive Fisher combinations

An individual cross-Fisher source in TFC6 need not be absolutely
integrable against all stable outer arrivals. For instance, a Gaussian
reference score grows at infinity while the outer law need have no
second moment. The exact identities above must not be extended through
that issue by a formal cancellation.

There is, however, a useful one-sided estimate for a positive
combination. Let B be any constant positive semidefinite phase matrix,
and suppose P is a convolution of a probability measure with the
Gaussian g_K of covariance 2K, K positive definite. Define

\[
I_B=\int P\nabla f^TB\nabla f,\qquad
\Psi_B=-2\operatorname{tr}(B D^2f)-\nabla f^TB\nabla f.
\tag{TFC11}
\]

Gaussian log-semiconvexity gives

\[
D^2f\succeq-\tfrac12K^{-1},\qquad
\Psi_B\le C_B:=\operatorname{tr}(BK^{-1}).
\tag{TFC12}
\]

Also \(\int P\Psi_B=I_B\ge0\), by integration by parts. Therefore
\(\int P(\Psi_B)_-\le C_B\). If j is the full convolved outer
receiving action of a row bounded above by L, with
\(m_R=\nu\{|w|>R\}<\infty\), then

\[
\int\Psi_B j\le2Lm_RC_B.
\tag{TFC13}
\]

Indeed every incoming test is at most C_B, while the outgoing negative
part is at most \(Lm_R\int P(\Psi_B)_-\). This proves the upper bound
directly, or as an upper bound on truncated source integrals. It does not
assert their absolute convergence when the negative incoming part is
infinite. In GDT, for \(B=L_sL_s^T\), the leverage estimate gives
\(C_B\le\beta^{-1}\), uniformly as the observation age tends to zero.

For comparison, if B contains a positive fixed spatial component,
\(C_B\) generally grows as 1/h. Thus TFC13 pays the full outer source
of the velocity Fisher functional uniformly in age, but it does not
pay a fixed spatial Fisher correction uniformly in age.

## 4. An admissible frozen prior where the retained velocity term is lower order

Fix \(\beta>0\), \(\theta>0\), \(c>\beta^2/\theta\), and b>=0.
At physical s=0 take the product birth prior

\[
\mu=\delta_0(dy)\otimes N(0,2b)(dv).
\tag{TFC14}
\]

After the exact GDT observation the phase density is Gaussian of
covariance \(2S_h\), where

\[
S_h=\begin{pmatrix}
ch+\beta h^2+\theta h^3/3&-\beta h-\theta h^2/2\\
-\beta h-\theta h^2/2&\beta+b+\theta h
\end{pmatrix}.
\tag{TFC15}
\]

For any p>1, direct Gaussian integration gives

\[
\int P^p\nabla\log P\otimes\nabla\log P
=\frac{\int P^p}{2p}S_h^{-1}.
\tag{TFC16}
\]

Consequently, with D=partial_v and E=partial_y,

\[
\frac{\int P^p|D\log P|^2}
     {\int P^p|E\log P|^2}
=\frac{ch+\beta h^2+\theta h^3/3}{\beta+b+\theta h}
=\frac{c}{\beta+b}h+O(h^2).
\tag{TFC17}
\]

For any fixed favorable velocity coefficient \(\lambda_0>0\), its
ratio to the positive c-weighted spatial Fisher term is therefore
\(\lambda_0h/(\beta+b)+O(h^2)\), tending to zero. The asymptotics are
uniform on compact positive admissible ranges of theta, c, beta and b.
A positive average over those amplitude ranges cannot supply a
uniform fractional reduction of the spatial term at the fine face.

The same obstruction is visible in a pointwise matrix attempt. In the
basis (D_s,E),

\[
\partial_hK=
\begin{pmatrix}
\theta&-(\beta+\theta h)\\
-(\beta+\theta h)&c+2\beta h+\theta h^2
\end{pmatrix}.
\tag{TFC18}
\]

For any fixed kappa<1 and any fixed delta>0, the proposed inequality
\(cEE^T\preceq\kappa\partial_hK+\delta L_sL_s^T\) fails at small h:
the E,E entry of the right minus left is
\((\kappa-1)c+O(h)<0\). The extra favorable velocity direction does
not alter this entry.

TFC14 is a legitimate frozen birth prior. It is not claimed to be the
phase law at every positive time of one actual elliptic kinetic process.
Thus TFC17--18 exclude the indicated *instantaneous* comparison only.
They leave open a temporally integrated gain using the full equation.

## 5. The precise remaining temporal gate

The useful signed term is \(-I_{EE}\) in the mixed line of TFC5.
Using it in a positive hypocoercive Fisher functional requires handling
the simultaneously present \(Ea\), \(D_sEa\), and positive spatial
Hessian terms. The GFT fixed-label potential controls gradients of a
under positive covariance directions; it does not already provide this
complete temporal combination. No bound on derivatives of the original
measurable row is available or assumed.

A valid next step would produce a positive time-dependent Fisher matrix
and a same-law estimate of all terms in its derivative, with a strict
spatial absorption margin after the actual time/observation integration.
Alternatively it could show that the exact nonlinear outer action and
the changing-cutoff tensor together provide that margin. TFC5 identifies
the terms such a proof must retain. Neither the spatial Krylov estimate
nor the target Hölder estimate is proved here.

## 6. Sources and review scope

- GDT, `gaussian_density_telescope_unit_spatial_debit.md`, blob
  `019c5427fdd1a1abe9b7ee83811b85831abea6ee`: exact covariance path,
  full physical equation, outer entropy action and unit-debit telescope.
- GFT, `gaussian_fixed_tensor_entropy_and_shear_geometry.md`, blob
  `b23ab2b0d716549e79b4621a2edfae7258285b9a`: fixed segment tensor,
  Gaussian likelihood bounds and positive-covariance de Bruijn identity.
- Coefficient audit of GDT, blob
  `935d4619b1d4a421d02578482a93665e43303a42`, correctly leaves the
  retained temporal Fisher gain open. The TFC18 matrix test was also
  independently communicated by /root/coefficient_potential.
- TFC5--17 are elementary calculations recorded with their explicit
  smoothness/integrability scopes. No external Fisher theorem is invoked.
