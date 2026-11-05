# The exact small-power factor does not normalize the KCR loss into entropy

Date: 2026-11-05. Author: /root/kjn_audit.
Abbreviation: KSE.
Status: exact endpoint-factor ledger and elementary concentration
calibration; complete auxiliary candidate, independent audit requested.
This is not a no-go theorem for a different direct entropy argument.

## 1. Sources inspected and the question

The question is whether the factor \(p-1\) in an actual covariance
rectangle can compensate KCR's geometric-sum loss as \(p\downarrow1\),
allowing the OEG core radius \(r\) to vanish with a varying exponent.

The complete sources read for this check are:

- [HPR](../../2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md),
  blob 21d444640e21f14562faea66169944a3793e6160, especially HPR5–15.
  Its reconstructed primary argument is for a continuous local
  kinetic martingale, not the present jump law.
- [PEA](../../2026-10-29-window/root_factorized_power_occupation.md),
  blob 6b070a27abe74cc07f319026ce1036ddfd7f0b54, and
  [its audit](../../2026-10-29-window/coupling_audit_factorized_power_occupation.md),
  blob 4008fd383d09be5fe7eb1c1e0b1fe9f29bb7a79f, especially
  PEA2–5. Its actual nonlocal law has a bounded Hilbert
  coefficient factorization, a proper subclass.
- [FHD](../../2026-10-30-second-window/flux_fine_scale_rectangle_hardy_debit.md),
  blob ec46a9ed0df4367cf12839b3b3e9e1679e5eed1c, retaining the
  separate tail, changing-label, and source-interface obligations.
- [OCL](../../2026-10-30-second-window/age_old_coefficient_linear_heat_identity.md),
  blob 8001060d2abef3b0f6d9862c37370e3d6d745613, for the
  relative old-coefficient factor and its actual parameter faces.
- [GAE](../../2026-10-30-second-window/age_gaussian_relative_amplitude_edge_obstruction.md),
  blob 42ab57cd09a925123d5afdc2ef280b82f710e8f2. Its fixed-power
  amplitude-edge counterdiagnostic is not automatically a statement
  about a separately normalized Shannon limit.

The new inputs are [KCR](krylov_jump_coarse_fractional_smoothing_criterion.md),
blob 6e00719a9c40c373e326cdeb74fe7d4c7ca93376, and
[UCD](krylov_jump_upper_core_density_cost.md),
blob 3c32b8cfb5197d9709bdf2d68bedab600fa6c427.

## 2. One small factor in the physical comparison

Set \(p=1+\delta\), with \(0<\delta\le1/2\).
For the absolute density power and covariance perspective,
\[
 {\cal H}_p(P)=\int P^p,\qquad
 {\cal V}_p(P,Q)=\int |Q|^2P^{p-2},
\]
the posterior-potential heat coercivity is bounded below by
\[
                         \frac{2(2-p)}p.
\]
It tends to two, rather than to zero, as \(\delta\downarrow0\).
The adverse physical coefficient-gradient term in HPR6 carries
\(p\delta\). Combining the two gives HPR10–11 with one factor
\(\delta\), times a coefficient having a nonzero finite limit.

PEA gives the same relevant count for its actual factorized jump law:
the adverse physical min-weight term in PEA3.3 has one factor
\(\delta\), while the auxiliary posterior coercivity in PEA2.2–4
is uniformly positive. Its successful rectangle yields an actual
single potential endpoint in PEA5.1. The coefficient of that endpoint
is \(C\delta\), which is small enough to absorb for a fixed exponent.
There is no extra logarithmic age sum in that successful argument.

Consequently, if a prospective unrestricted rectangle has a covariance
debit \({\cal D}_p\), the relevant factor has the form
\[
               {\cal E}_p-{\cal I}_p
                         \le C_p\delta\,{\cal D}_p
                             +\text{other retained terms},
 \tag{KSE1}
\]
where \(C_p\) stays bounded near one in the displayed local comparison.
This formula records a factor count, not an assertion that the
unrestricted nonlocal rectangle has been assembled. Its Taylor,
tail, current, label, face, and source terms remain separate.

## 3. KCR cancels that factor at the power level

Put \(D=d(\sigma+2)\), \(H\le1\), and
\[
       \gamma_p=\frac{1-1/p}{\sigma}=\frac{\delta}{p\sigma}.
\]
UCD and convolution contraction bound the physically integrated
KCR sum by
\[
 \int_0^1\mathfrak F_p(\mu_t^r;H)\,dt
 \le C_p r^{-D\delta}
          \sum_{n\ge0}(2^{-n-1}H)^{\gamma_p}
 =C_p r^{-D\delta}
           \frac{(H/2)^{\gamma_p}}{1-2^{-\gamma_p}}.
 \tag{KSE2}
\]
The UCD proof constants are bounded on a sufficiently small fixed
interval \(1<p\le1+\delta_0\): both integrability denominators
\(1-Q(1-1/p)\) and \(1-Q(p-1)\) then stay positive.
The Fourier interpolation and cone-gradient constants used in KCR
are also bounded on such an interval. Thus the geometric denominator
is the explicit endpoint loss here.

For fixed \(H>0\),
\[
 \frac{\delta(H/2)^{\gamma_p}}{1-2^{-\gamma_p}}
                  \longrightarrow\frac{\sigma}{\log2}.
 \tag{KSE3}
\]
One physical factor \(\delta\) therefore cancels the \(1/\delta\)
sum. If \(\delta\log(1/r)\) stays bounded, the product of the
right side of KSE2 with \(\delta\) remains bounded.

This yields an order-one power debit. It does not make the debit
small by sending \(p\) to one, and it does not furnish a fixed
\(p>1\) bound as \(r\) vanishes. Shrinking \(H\) with \(p\) is a
different simultaneous observation limit whose other edges and source
interface would have to be recomputed; KSE3 keeps the fixed window
used by the criterion.

## 4. Shannon normalization spends the same small factor

For a fixed finite mass \(M=\int P\), the normalized power is
\[
              \frac{{\cal H}_{1+\delta}(P)-M}{\delta}.
\]
When its entropy is integrable, its limit is \(\int P\log P\).
On a bounded reference space, or for relative densities of fixed
finite populations, the positive entropy part is the relevant
uniform-integrability quantity.

Subtracting the conserved mass from both edges of KSE1 and dividing
by \(\delta\) gives
\[
 \frac{({\cal E}_{1+\delta}-M_E)
           -({\cal I}_{1+\delta}-M_I)}{\delta}
                  \le C_{1+\delta}{\cal D}_{1+\delta}
                      +\text{normalized remaining terms}.
 \tag{KSE4}
\]
The available KCR/UCD payment on the right is now KSE2 itself:
it has order \(\delta^{-1}r^{-D\delta}\). There is no second
small factor in the recorded comparison.

The critical potential cannot generally be removed as a constant mass:
\[
                      {\cal V}_1(P,Q)=\int |Q|^2/P
\]
still changes under observation when its latent coefficient label
is nonconstant. Its smoothing loss need not be \(O(\delta)\).

Here is an exact scalar illustration. Let \(Z\sim N(0,1)\),
\(B(Z)=b_0+\varepsilon\cos(\kappa Z)\), where
\(b_0>|\varepsilon|>0\) and \(\kappa>0\), and observe
\(Y=Z+\sqrt{2\theta}\,N\) with an independent standard Gaussian.
Let \(P_\theta\) be the density of \(Y\), and let \(Q_\theta\)
be the \(B\)-weighted density. Gaussian conditioning gives
\[
 E[\cos(\kappa Z)\mid Y]
 =e^{-\kappa^2\theta/(1+2\theta)}
                          \cos\!\left(\frac{\kappa Y}{1+2\theta}\right).
\]
Therefore
\[
 {\cal V}_1(\theta)
 =b_0^2+2b_0\varepsilon e^{-\kappa^2/2}
       +\varepsilon^2 e^{-\kappa^2}
                              \cosh\!\left(\frac{\kappa^2}{1+2\theta}\right).
 \tag{KSE5}
\]
For \(\theta_0<\theta_1\), its loss is strictly positive and
independent of \(\delta\). All laws and labels in this illustration
are smooth or bounded as required. It is an observation calculation,
not an asserted realization of a selected native row.

For the old coefficient in a relative-power balance, OCL uses
\(Q_{\rm old}=\delta\, n^p m^{1-p}(C-B)\). Its small endpoint factor
also disappears when one divides the whole power balance by
\(\delta\). OCL retains its finite covariance faces and
\(O(\delta/\eta)\) face bound before this division; neither becomes
a paid fixed-source Shannon endpoint by renaming the potential.

## 5. An exact concentration calibration for the varying exponent

On the unit interval with Lebesgue reference probability, set
\[
                    f_r=r^{-D}1_{[0,r^D]},\qquad0<r<1.
\]
Its mass is one and it obeys the same polynomial density ceiling.
For every \(\delta>0\),
\[
 \int f_r^{1+\delta}=r^{-D\delta},\qquad
 \int f_r\log f_r=D\log(1/r).
 \tag{KSE6}
\]
If \(\delta(r)=c/\log(1/r)\), its varying power is exactly
\(e^{Dc}\), while its entropy diverges. The family puts mass one on
sets of vanishing reference measure, so it is not uniformly integrable.
If \(\delta(r)=1/\log^2(1/r)\), the varying power even tends to one;
the entropy still diverges. Thus convergence of that moment to mass
is insufficient without a rate on the \(\delta\) scale.

This example is a functional calibration only. It is not claimed
to arise from an actual OEG law. It shows that the precise bounds
currently derived from KCR/UCD cannot, by themselves, imply an Orlicz
or source-concentration contradiction.

A sufficient uniform estimate would instead have the form
\[
              \int f_r^{1+\delta(r)}\le1+C\delta(r).
 \tag{KSE7}
\]
Indeed \(x\log x\le(x^{1+\delta}-x)/\delta\) for \(x>0\);
on a finite reference space the negative part is uniformly bounded.
KSE7 therefore controls the positive entropy and gives uniform
integrability. Neither KSE1–3 nor UCD proves KSE7.

## 6. Remaining admissible route

A direct bounded relative-Shannon estimate at a fixed retained
velocity observation would still be useful: relative entropy is
superlinear in the density ratio and decreases under the base
projection, so it can supply the uniform integrability needed by
the source-concentration interface. The present ledger does not
refute that route.

It identifies its missing payment precisely: control the critical
\(p=1\) covariance/old-coefficient loss with the actual physical
equation and all its current, tail, label, observation, and boundary
terms, or prove a normalized estimate with the mass-plus-\(O(p-1)\)
precision of KSE7. Merely cancelling the one geometric
\(1/(p-1)\) factor at the unnormalized power level supplies neither.

