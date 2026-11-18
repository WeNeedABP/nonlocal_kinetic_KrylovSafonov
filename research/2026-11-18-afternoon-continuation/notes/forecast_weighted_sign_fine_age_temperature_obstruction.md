# WSP30 — Weighted sign and the temperature/noise/fine-age parameter obstruction

**18 November 2026, version 1.** A rigorous parameter audit of the proposed closure that discards positive native reserves, bounds the negative current and the Gaussian copy by relative age clocks, and then uses a power age weight. It identifies a failure of that closure argument. It does not rule out an actual native coercivity theorem or resolve the target.

Sources: OAC30 0cc83971bd68d383e4a5af2fba6ef5ba9265dc20, audit fb5c858f01e2aed02372c01088077397e8dd244a; FHK30 ee233e57159a010da309ca588757cce51fe0bd01; GHT30 v2 a2fe314a692fe2958f16d5e988589b23226fb020. The proposed sublinear native-height clock is used only as a hypothetical favorable input in the scaling discussion.

## 1. The weighted derivative has a favorable sign, but it must pay the copy too

Let \(r=T-t\), and suppose the exact risk ledger is
\[
 \partial_t E=\mathcal N-\mathcal D .
\]
Then
\[
 \boxed{\quad
 \partial_t(r^{-\gamma}E)
 =r^{-\gamma}\left[\mathcal N-\mathcal D
                             +{\gamma E\over r}\right].
 \quad}                                                     \tag{1}
\]
The plus sign in the last term is correct. If one proves only
\[
 \mathcal N\ge-\Gamma_N E/r,\qquad
 \mathcal D\le\Gamma_D E/r,
\]
then a nonnegative weighted derivative requires
\[
 \gamma\ge\Gamma_N+\Gamma_D .                         \tag{2}
\]
A small or sublinear bound for \(\Gamma_N\) alone does not suffice.

## 2. OAC's admissible starting fine age depends on c

OAC chooses
\[
 K_{\rm n}\ge {1\over4\sigma c},\qquad
 R_L=\sqrt{K_{\rm n}L},\qquad L=\log(1/r),
\]
and requires
\[
 \log(C_\sigma R_L)\le {L\over2\sigma}.
 \tag{3}
\]
For the OAC proof AS WRITTEN, (3) is equivalent to
\[
 L\ge\sigma\log K_{\rm n}+\sigma\log L
                         +2\sigma\log C_\sigma.
 \tag{4}
\]
Consequently its \(L_0\) cannot be fixed before \(c\downarrow0\):
\[
 L_0(c)\ge\sigma\log(1/c)+\sigma\log L_0(c)-C_\sigma.
 \tag{5}
\]
In particular the permitted \(r_0=e^{-L_0}\) satisfies a bound of the form
\[
 r_0(c)\le C_\sigma
                    \left({c\over L_0(c)}\right)^\sigma.
 \tag{6}
\]
OAC correctly declares \(c\) fixed before alpha and allows this dependence. The invalid step would be to reuse one \(r_0\) while subsequently sending \(c\) to zero.

This dependence has a concrete Gaussian origin. A bad-noise mass that must beat \(e^{C/c}\) requires a Gaussian radius of order at least \(c^{-1/2}\). At fixed positive observation age and covariance amplitude, that radius eventually destroys the sharp spatial separation of the good inputs.

## 3. Retaining the Gaussian amplitude improves the cutoff but creates a critical scaling

Write \(\eta=1-\sigma/2\in(0,1)\). The hypothetical favorable negative-native estimate considered in this route has scale
\[
 \Gamma_N\asymp
       \theta^{-\sigma/2}c^{-\eta}
\]
when the actual normalized height is of size \(1/c\).

Retaining the amplitude in the good-noise geometry suggests
\(\theta=\ell c\), with a fixed ratio \(\ell>0\). Then the Gaussian cutoff size
\(\sqrt{\theta K_{\rm n}L}\) depends on \(\ell,L\), not separately on \(c\), and
\[
 \Gamma_N\asymp {\ell^{-\sigma/2}\over c}.            \tag{7}
\]
Thus shrinking the covariance proportionally to \(c\) removes the apparent sublinear advantage: the clock is now of order \(1/c\), the same order as OAC's fine exponent
\[
 \kappa={p\over64\sigma c}.
\]
A large fixed \(\ell\) can improve the native constant in (7), so scaling alone is NOT an impossibility theorem. The Gaussian copy is the separate obstruction that must still be checked.

Even the weakest good-noise separation of two velocity inputs at distance one requires, up to structural constants,
\[
 r_0^{2/\sigma}\theta K_{\rm n}L_0\lesssim1.
\]
At \(\theta=\ell c\), this gives
\[
 \ell r_0^{2/\sigma}L_0\lesssim1.                    \tag{8}
\]
The strict power-margin condition used in OAC is stronger. Thus the product \(\ell r_0^{2/\sigma}\) cannot simultaneously be made arbitrarily large by increasing the noise ratio while preserving this fine face.

## 4. Exact two-atom calibration of the relative Gaussian-copy clock

This is an observation calculation, not a proposed actual kinetic solution.

Put \(a=2/\sigma\). Use the compatible covariance
\[
 \Omega_r=2\theta r^a
 \begin{pmatrix}
 r^2/(a+2)&r/(a+1)\\
 r/(a+1)&1/a
 \end{pmatrix}\otimes I_d.
\]
Take two unit-mass latent atoms at the same position, with velocity difference \(v\), \(|v|=1\). Their forecast separation is
\(L_r=(rv,v)\). For the two-slot geometric risk,
\[
 E_r=\exp[-B_r],\qquad
 B_r={p(1-p)(a+1)\over2\theta r^a}.
 \tag{9}
\]
The exact pure-covariance copy is
\[
 \boxed{\quad
 {\mathcal D_r\over E_r}
 ={p(1-p)(a+1)^2\over\theta r^{a+1}}
 ={2(a+1)B_r\over r}.
 \quad}                                                     \tag{10}
\]
To check the constants, invert the displayed \(2\times2\) covariance block:
\[
 L_r^{\mathsf T}\Omega_r^{-1}L_r
 ={a+1\over\theta r^a},\qquad
 D_r^{\mathsf T}\Omega_r^{-1}L_r
 ={a+1\over\theta r^a}v,\quad D_r=(rI,I)^{\mathsf T}.
\]
Substitution into the actual geometric Gaussian-copy formula gives (9)--(10).

Therefore any relative-copy upper bound valid for arbitrary such normalized compact priors and all \(r\ge r_0\) must have
\[
 \Gamma_D\ge
 {p(1-p)(a+1)^2\over\theta r_0^{2/\sigma}}.
 \tag{11}
\]
At \(\theta=\ell c\),
\[
 \Gamma_D\ge
 {p(1-p)(a+1)^2\over c\,\ell r_0^{2/\sigma}}.
\]
Combining this with the necessary cutoff relation (8) makes its coefficient at least of order \(L_0/c\), rather than a quantity sublinear in \(1/c\).

This defeats the proposed inference that a normalized compact core makes the copy coefficient independent of \(c\) after the covariance is also scaled as \(c\). Compact support alone does not do that.

There is an even simpler check on using a UNIFORM power clock for the copy. At the finest coarse age \(r_0=e^{-L_0}\), (11) means
\(\gamma\ge2(a+1)B_{r_0}\). The weighted fine value of this same exact Gaussian pair then has logarithm
\[
 \log(r_0^{-\gamma}E_{r_0})
 =\gamma L_0-B_{r_0}
 \ge [\,2(a+1)L_0-1\,]B_{r_0}.
 \tag{12}
\]
For \(L_0>1/[2(a+1)]\), it grows instead of becoming small. Thus a worst-age relative-copy clock cannot be inserted into the power integrating factor and then ignored when checking the fine face.

Equation (12) is a calibration of that proof strategy. It is not a claim that the true native current of two actual evolving populations vanishes.

## 5. A fixed-age Gaussian floor exposes an omitted c-dependent prefactor

For fixed positive \(r,\theta\), the exact risk (9) is strictly positive and independent of \(c\) if the two sending heights are zero. Consequently an estimate of the form
\[
 E_r\le C\exp(C_0/c)\,r^{\kappa_0/c}
 \tag{13}
\]
cannot hold for ALL sufficiently small \(c\) at that same age once
\(\kappa_0\log(1/r)>C_0\): its right side would tend to zero.

A valid estimate must therefore retain at least one of the following: a \(c\)-dependent admissible fine age, an additional \(c\)-dependent Gaussian moment/cutoff prefactor, or a \(c\)-dependent covariance. OAC does retain the first dependence. If the third is used to repair it, the actual copy clock (10) must be carried along.

Direct high-Gaussian-moment estimates exhibit the same issue: a moment of order proportional to \(1/c\) generally has logarithm of order \(\log(1/c)/c\). Replacing such a prefactor by \(\exp(C_0/c)\) with fixed \(C_0\) is unjustified.

## 6. Consequence and surviving route

The sign of the power weight is favorable, but the optimistic parameter closure does not follow from the stated negative-native and fine-face estimates. The admissible starting fine age and the copy constant cannot be selected independently of the exponential temperature.

This note does NOT prove that every refined cutoff or entropy argument must fail. It does show that any successful refinement must use more than a uniform relative upper bound on the actual Gaussian copy followed by a power integrating factor. Retaining a positive native reserve against the copy, using the actual physical-time law, or obtaining a genuinely stronger risk-dependent comparison remains possible.

The original target and its quantifiers are unchanged and remain unresolved.
