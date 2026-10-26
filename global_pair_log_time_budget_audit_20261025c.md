# Independent audit of the global actual-law pair-log budget

Date: 2026-10-25. Auditor: /root/phase_selection/audit_pas/audit_cantor.
Verdict: **NO GAP FOUND in GPL1--3 under their stated actual-process
construction and localization assumptions.** The logarithmic time
budget holds for independent actual copies, including the specified
unnormalized killed version. GPL4 is not a proved interpolation
theorem; the separately audited TQG construction refutes it.

## 1. Frozen provenance and exact scope

| Source | SHA256 | Git blob |
|---|---|---|
| global_pair_log_time_budget_20261025c.md (GPL) | ca1e48e4cab264ff1857fe6fb723cf2b6b836fca1f997bac9a7e0d5cd5b4f22a | 56328226fa46f8b0c2745e118816623f22635575 |
| tiled_quadrant_global_log_obstruction_20261025c.md (TQG) | fba33a71326ef428550cf0ccbe0c9b7727373c25d70b0a06d7f236f1bbc7363c | 4ab67c77834298acac4de80d275a09cf888de70d |

The author supplied these frozen versions. I read both complete files
and independently verified their local hashes. The audit reconstructs
the generator estimate and the process argument; it does not rely on
an earlier cusp estimate or numerical probe. TQG is separately reviewed
in tiled_quadrant_global_log_audit_20261025c.md. No source or checkpoint
file was edited.

Here \(d\ge1\), \(0<\sigma<2\), and the two copies are independent copies
of the actual one-coordinate law. At each current phase state, their
predictable retained velocity kernels are increment-even and satisfy
\[
 \lambda|w|^{-d-\sigma}\le k_i(t,w)
       \le\Lambda|w|^{-d-\sigma},\qquad 0<|w|\le1.
\]
There is zero velocity drift, finite initial velocity second moment,
and a nonexplosive actual construction with bounded-test Dynkin
formula and the stated moment localization. GPL does not prove that
construction for every measurable coefficient field; it proves the
estimate once that explicit interface is supplied. Spatial kinetic
drift is unchanged, but annihilates this velocity-only test.
Full tails beyond unit velocity increments are not included in the
conservative moment bound.

## 2. Uniform critical-cusp lower bound

Let \(A=V_1-V_2\), \(0<\varepsilon\le1\), and
\[
 \psi_\varepsilon(A)=(\varepsilon^2+|A|^2)^{\sigma/2},
 \qquad r=\varepsilon+|A|.
\]
The Hessian formula implies
\[
 \|\nabla^2\psi_\varepsilon(x)\|
              \le C_{d,\sigma}(\varepsilon+|x|)^{\sigma-2}.
\]
Fix a sufficiently small constant \(c_0>0\).
For \(|w|\le c_0r\), all points on both line segments between
\(A\) and \(A\pm w\) have \(\varepsilon+|x|\asymp r\).
This follows either from \(\varepsilon\ge r/2\), or from
\(|A|\ge r/2\) and the smallness of \(c_0\).
The negative part of the centered second difference is consequently
bounded by \(Cr^{\sigma-2}|w|^2\).
Its integrated cost is at most
\[
 C\Lambda r^{\sigma-2}
     \int_0^{\min(c_0r,1)}s^{1-\sigma}\,ds
 \le C_{d,\sigma}\Lambda.
\]
The last inequality also covers large \(r\), since \(\sigma<2\).

On the intermediate region
\(c_0r\le|w|\le\min(C_0r,1)\), the second difference is bounded
below by \(-2\psi_\varepsilon(A)\ge-Cr^\sigma\).
Integration of this lower bound costs at most another
\(C_{d,\sigma}\Lambda\), with constants depending on the fixed
ratio \(C_0/c_0\).

Choose \(C_0\) large enough, depending only on \(\sigma\).
On \(C_0r\le|w|\le1\),
\[
 \psi_\varepsilon(A+w)+\psi_\varepsilon(A-w)
                 -2\psi_\varepsilon(A)\ge c_\sigma|w|^\sigma.
\]
Indeed \(|A\pm w|\ge(1-1/C_0)|w|\), whereas the subtracted
central value is at most \(2C_0^{-\sigma}|w|^\sigma\).
This estimate is uniform in the direction of \(w\), so the lower
ellipticity bound integrates to a positive multiple of
\[
 \lambda\int_{C_0r}^1\frac{ds}{s}.
\]
If this annulus is empty, \(\log_+(1/r)\) is uniformly bounded;
the preceding negative estimates and an enlarged constant give the
same conclusion. Thus each retained coordinate contributes a lower
bound of the required form.

For the second copy the pair difference changes by \(-w\).
Increment evenness gives the same centered formula, including its
factor \(1/2\). Summing both contributions only changes positive
constants. Therefore
\[
 L_{\rm pair}\psi_\varepsilon(A)
 \ge c_{d,\sigma}\lambda
          \log_+\frac1{\varepsilon+|A|}
        -C_{d,\sigma}\Lambda.
\]
This argument uses increment evenness at the current source state,
not symmetry between source and target velocities, nor equality of
the two current kernels.

## 3. The small-jump cutoff order is necessary and correctly stated

At fixed \(\varepsilon>0\),
\(\|\nabla^2\psi_\varepsilon\|_\infty
\le C_\sigma\varepsilon^{\sigma-2}\).
Discarding all increments of size below \(\delta\) therefore changes
the centered generator by at most
\[
 C_{d,\sigma}\Lambda
       \varepsilon^{\sigma-2}\delta^{2-\sigma},
\]
uniformly in the pair state. The source's finite-cutoff approximation
can thus pass \(\delta\downarrow0\) first at fixed \(\varepsilon\).
After this passage the uniform cusp lower bound applies, and only
then is \(\varepsilon\downarrow0\) taken.

At a fixed positive cutoff, an initially coincident compound-Poisson
pair retains a positive probability of no jumps. Its true diagonal
pair-log is then infinite. Also its cusp generator at \(A=0\) is
limited by a multiple of \(\log(1/\delta)\).
Consequently an estimate uniform for \(\varepsilon\ll\delta\) would
be false. The frozen GPL text explicitly avoids this error; no
interchange of those two limits is used in this audit.

## 4. Dynkin, moments, and the conservative global time budget

For each retained coordinate, increment evenness and zero drift give
\[
 L_i|V_i|^2=\int_{|w|\le1}|w|^2k_i(t,w)\,dw
               \le C_{d,\sigma}\Lambda.
\]
For \(\sigma\ge1\), this identity is understood through centered
increments or the compensated jump convention; no absolutely
convergent first-moment integral of the kernel is assumed.
The bounded-test construction and second-moment localization then give
\[
 \mathbb E(|V_1(t)|^2+|V_2(t)|^2)
 \le\mathbb E(|V_1(0)|^2+|V_2(0)|^2)
                   +C_{d,\sigma}\Lambda t.
\]

At fixed \(\varepsilon\), the cusp has bounded Hessian, and its
centered retained generator is bounded in absolute value by a finite
\(\varepsilon\)-dependent constant. Its endpoint satisfies
\[
 \psi_\varepsilon(V_1-V_2)
       \le C_\sigma(1+|V_1|^2+|V_2|^2).
\]
These bounds justify the unbounded test by the assumed localization,
with moment control at the endpoint. Dynkin and the pointwise lower
bound yield, for \(T\le1\),
\[
 c\lambda\int_0^T
   \mathbb E\log_+\frac1{\varepsilon+|V_1(t)-V_2(t)|}\,dt
 \le \mathbb E\psi_\varepsilon(A_T)
          -\mathbb E\psi_\varepsilon(A_0)+C\Lambda T
 \le C[1+\mathbb E|V_1(0)|^2+\mathbb E|V_2(0)|^2].
\]
Discarding the nonpositive initial-endpoint term is legitimate.

Independence of the complete actual copies makes the integrand exactly
the product of the actual global velocity marginals:
\[
 \mathbb E\Phi(V_1(t),V_2(t))
       =\int\rho_t(dv)\rho_t(dw)\Phi(v,w).
\]
No spatial-posterior conditioning, same-label reselection, or
common-clock latent construction is introduced. Letting
\(\varepsilon\downarrow0\) and using monotone convergence proves
GPL3.1 for the unregularized pair-log. Finiteness of the time
integral implies its source is finite for almost every physical time.
An infinite diagonal value at the initial time does not violate this
integral conclusion.

## 5. Killing and the compatible frozen endpoint

Let \(\tau=\min(\tau_1,\tau_2)\) be the first of the two independently
constructed localization or killing times. Before \(\tau\), both copies
have their actual retained characteristics. After \(\tau\), freeze
the pair and disable further evolution.

For ordinary stopping after a retained jump, the frozen endpoint
contains that retained jump. The jump has size at most one, and
the same stopped second-moment argument applies. For big-jump killing
before applying the large mark, the auxiliary frozen state records
both pre-kill retained velocities. The killing transition then leaves
the pair test and the sum of squared retained velocities unchanged.
Its contribution to each generator is zero. This construction is
essential: an endpoint after applying an unrestricted large mark
need not have a second moment.

Thus Dynkin for the frozen pair gives exactly the previous estimate
with the time source multiplied by \(\mathbf1_{\{t<\tau\}}\), and the
same endpoint moment bound. Although the frozen pair is no longer
independent after the first death, that is irrelevant. On the event
that both original copies are alive, independence gives
\[
 \mathbb E[\mathbf1_{\{t<\tau_1\}}\mathbf1_{\{t<\tau_2\}}
                   \Phi(V_1(t),V_2(t))]
 =\int\rho_t^{\rm kill}(dv)\rho_t^{\rm kill}(dw)\Phi(v,w).
\]
This proves GPL3.2 with a constant paid by the initial moments and
\(d,\sigma,\lambda,\Lambda\).
The measures are subprobabilities. Dividing them by their possibly
small surviving masses is not part of this result and would require
additional control.

## 6. Final scope and relation to TQG

The positive proof passes in the frozen version. Its two subtle
interfaces, the order of small-jump limits and the pre-large-mark
frozen endpoint, are explicitly correct. The estimate applies to
actual independent copies with the assumed Dynkin construction, not
merely to a formal product generator.

GPL4's strengthened interpolation is expressly a former research
question, and TQG refutes it on a smooth centered class. That failure
does not contradict the global time budget: global pair-log by itself,
even with the displayed shape and moment terms, does not dominate
the spatially selected full negative potential. Neither GPL nor TQG
proves or disproves a different time-integrated functional mechanism.
Full stable tails without killing, survival normalization, variable
mass/mean transport in the proposed functional, and the target
regularity theorem remain outside this audited result.
