# A one-sided semiconcave selector with no observation-width loss

Date: 2026-11-19. Author: `/root`.

Status: new auxiliary row-selection and actual-law theorem candidate;
independent audit requested. Its source passage is separated below from
the elementary selector estimates. It does not close the final
colour-retention/common-mass inequality or prove the unrestricted target.

## 1. What is old and what is changed

The correct upper-baseline sign is already in FEC,
`research/2026-10-28-window/reset_trace_full_class_envelope_cutoff_diagnostic.md`,
blob `6fac4ef5a9bf5f7a6c23a9ad64a9170fc5d39138`.
I read that complete note. Its independent audit is
`counterexample_probe_full_cutoff_diagnostic_audit.md`,
blob `f57d65f5f5b42908d3419808deb9c538630e4d5b`.
FEC replaces the small core by the UPPER coefficient, so only the
positive second difference is paid by semiconcavity. It retains two
unresolved quantitative interfaces; neither is silently discarded here.

The current contribution is the following combination:

1. A relative one-sided selector, with estimates uniform in every extra
   observation width.
2. The full inverse-Gramian focusing field has a preterminal positive
   floor and a uniform upper second-difference bound.
3. The new fixed native-height guard supplies a GLOBAL original source.
4. The resulting row is a finite L1 thinning of an additive upper
   reference at every preterminal horizon. This supplies both an actual
   law and a density bound for a direct source passage.
5. A no-proposal event supplies a common component directly, without
   squaring the reference overlap or requiring a terminal density.

The global source is the one from
`mollification_global_height_guard_and_conditional_action.md`,
blob `8640beed086a04e7a13c4191372426f749e8aa2b`,
reviewed at `f1e25fa750647684ec760a00c74062c2bfa4cf96`.
The cap-independent modulus and semiconcavity are S5--S6 in
`mollification_remaining_time_stable_smoothing.md`,
blob `c4d19502b439f8e5c936203ae15d5316093458c6`,
reviewed at `90f82f2b13da1e0808a9772a3ac2674f6fb60d85`.

This is not the midpoint selector from the earlier path-equivalence
note. The asymmetry of the choice of REFERENCE coefficient is essential.
Every actual increment row below remains even in w.

## 2. An elementary one-sided selector theorem

Let \(0<\ell<u<\infty\), \(0<\sigma<2\), and
\(\nu(dw)=|w|^{-d-\sigma}\,dw\). At a fixed time and phase, let \(F>0\)
and let its centered differences along the actual kinetic jump
\(J_cw=(cw,w)\) satisfy

\[
 D(w):=\delta_{J_cw}^2F,\qquad D(w)_+\leq 2K_F|w|^2.
 \tag{U1}
\]

Let \(e>0\) and set

\[
 q(w)=u-(u-\ell)\frac{D(w)_+}
                      {\sqrt{D(w)_+^2+e^2F^2}}.
 \tag{U2}
\]

This is measurable and even, and \(\ell\leq q\leq u\).
For \(D\leq0\) it is exactly the minimizer \(q=u\); only the positive
part is rounded. With the usual half-centered normalization,

\[
 0\leq L_qF-P^-F
  =\frac{u-\ell}{2}\int_{\{D>0\}}
          D\left(1-\frac{D}{\sqrt{D^2+e^2F^2}}\right)\nu(dw).
 \tag{U3}
\]

For \(x,a\geq0\),
\(x(1-x/\sqrt{x^2+a^2})\leq\min(x,a)\).
The complete radial integration, splitting at
\((eF/(2K_F))^{1/2}\), gives

\[
 L_qF-P^-F
 \leq C K_F^{\sigma/2}(eF)^{1-\sigma/2}.
 \tag{U4}
\]

The constant contains \(u-\ell,d,\sigma\). This includes every outer
mark and uses no bounded receiving domain.

Likewise,

\[
 0\leq u-q(w)
 \leq (u-\ell)\min\left(1,\frac{2K_F|w|^2}{eF}\right),
 \tag{U5}
\]
and therefore
\[
 \int (u-q)\,\nu(dw)
       +\int (u-q)^2\,\nu(dw)
       \leq C\left(\frac{K_F}{eF}\right)^{\sigma/2}.
 \tag{U6}
\]

For the squared integral one can either integrate the squared minimum
or use boundedness times the first integral. In particular this is
finite L1 row variation, not merely a critical square-Dini budget.

If \(F\geq m(t)>0\) and (U1) holds uniformly in phase, the deterministic
upper envelope
\[
 \rho_t(w)=(u-\ell)
       \min\left(1,\frac{2K_F(t)|w|^2}{e(t)m(t)}\right)
 \tag{U7}
\]
dominates \(u-q(t,z,w)\) at every source. It is even, integrable
against \(\nu\), and at most \(u-\ell\).

No absolute Hessian estimate enters (U4)--(U7). Large NEGATIVE
curvature is allowed, including the negative singular Hessian of an
inf-envelope. This is why an observation-width factor is absent.

## 3. The focusing source and its exact parameter powers

For the globally guarded union envelope use
\[
 c=T-t,\quad
 F=\min\big((U+Sc)^\beta,M^\beta\big),\quad
 0<\beta<\min(1/2,\sigma/2),\quad ST<M.
\]
At a fixed preterminal time,
\[
 m(t)=(Sc)^\beta,\qquad
 K_F(t)=\beta(Sc)^{\beta-1}K(c),\qquad
 K(c)\leq C Q_0 c^{-2/\sigma}L(c)^p,
 \quad L(c)=\log(eT/c).
 \tag{U8}
\]

Thus the decisive quotient is
\[
 \frac{K_F(t)}{m(t)}
       =\frac{\beta K(c)}{Sc}
       \leq C\frac{\beta Q_0}{S}
                   c^{-1-2/\sigma}L(c)^p.
 \tag{U9}
\]
It contains neither a classical Hessian nor a mollification precision.

Write the full globally valid transformed source as
\[
 \partial_tF+P^-F\leq a_0(t)F-\mathcal R,\qquad
 \mathcal R\geq c_R\int|\delta_{J_cw}^2F|\nu(dw).
 \tag{U10}
\]
Any finite original classical residual is retained as its stated
additional source before its j-first limit. The guard and full
receiving comparisons are part of this premise. It is not asserted
for arbitrary semiconcave functions.

Then (U4) yields, on the SAME field and row,
\[
 \partial_tF+L_qF
       \leq [a_0(t)+a_e(t)]F-\mathcal R,\qquad
 a_e(t)=C e(t)^{1-\sigma/2}
                    \left(\frac{K_F(t)}{m(t)}\right)^{\sigma/2}.
 \tag{U11}
\]

Choose \(e(t)=e_0(c/T)^k\). The sufficient focusing condition is now
\[
                 k>\frac{\sigma}{2-\sigma}.                \tag{U12}
\]
Indeed, putting \(D_1=(\beta Q_0/(ST))^{\sigma/2}\),
\[
 \int_0^T a_e(t)\,dt
       \leq C_{k,p,\sigma}D_1 e_0^{\,1-\sigma/2}.             \tag{U13}
\]
After substituting \(c=Ts\), the remaining integral is
\(\int_0^1s^{-1-\sigma/2+k(1-\sigma/2)}
               \log(e/s)^{p\sigma/2}\,ds<\infty\).

On \(0\leq t\leq T/2\), (U6)--(U9) give
\[
 A_{\rm prop}:=\int_0^{T/2}\!\!\int\rho_t(w)\nu(dw)\,dt
       \leq C_{k,p,\sigma}D_1e_0^{-\sigma/2}.                 \tag{U14}
\]
The same form holds for any fixed preterminal fraction, with its own
constant. These two bounds still trade reaction against proposal cost.
They remove the INDEPENDENT observation-precision tradeoff; they do
not remove every quantitative tradeoff in the native argument.

## 4. Actual preterminal law by finite thinning

On a fixed horizon [0,t0], t0<T, let
\[
 k_*(t,w)=u-\rho_t(w).
\]
This deterministic time-and-mark multiplier lies in [ell,u].
Construct its additive kinetic process, and independently a finite
Poisson proposal process of intensity \(\rho_t(w)\nu(dw)\,dt\).
At a proposal mark accept the actual jump with probability
\[
       \frac{q(t,z,w)-k_*(t,w)}{\rho_t(w)}
       \quad\hbox{when }\rho_t(w)>0.
\]
This lies in [0,1]. Between proposals the process is the additive
\(k_*\) process. Standard chronological finite interlacing therefore
gives an actual Markov law with precisely multiplier q and proves
uniqueness on the preterminal horizon; no regularity of q in z is
required for this construction. The zero proposal set is harmless.

The same construction conditionally at any restart gives a common
transition family. The full law for t<T is consistent as t0 increases.
Bounded stable characteristics give stochastic continuity and a cadlag
limit at T, as in the previous focusing construction. The possible
singularity of a terminal image is not excluded or needed.

Because \(q\leq u\), its likelihood relative to the additive upper
reference satisfies
\[
 \mathcal L_{t_0}
 =\exp\!\left(\int\log(q/u)\,dN+
                 \int(u-q)\nu(dw)\,dt\right)
 \leq e^{A_{\rm prop}}.                                    \tag{U15}
\]
The log product is well-defined: q/u stays uniformly positive and
\(\int(u-q)\nu\) has the deterministic finite bound. Finite-rate
likelihood approximations, followed by dominated/L1 limits, give the
same identity and its conditional version.

Consequently every positive-age preterminal phase marginal obeys
\[
 \mu_{t_0}\leq e^{A_{\rm prop}}\mu^{\,u}_{t_0},                \tag{U16}
\]
where the right side is the additive kinetic stable reference from
the same entrance. In particular, away from the entrance time its
density is bounded on phase space by the corresponding reference
density bound. The statement is about this one-sided selected row,
not about all admissible rough kinetic rows.

## 5. A direct common component from the no-proposal event

Let two entrances use the SAME q. On the event of no proposal before
t0, each actual path equals its additive k_* path; the event is
independent of that additive path and has probability \(e^{-A_{\rm prop}}\).
Hence
\[
        \mu^i_{t_0}\geq e^{-A_{\rm prop}}\mu^{*,i}_{t_0}.
 \tag{U17}
\]

Write the additive k_* law as the convolution of the constant ell
kinetic stable law and the independent additive remainder k_*-ell.
The latter law is the SAME for both entrances. Positive convolution
preserves a common submeasure. Therefore, if the two constant-ell
entrance laws have a common submeasure of mass \(\beta_0(t_0)>0\),
\[
 \mu^0_{t_0}\wedge\mu^1_{t_0}
       \hbox{ has mass at least }
               e^{-A_{\rm prop}}\beta_0(t_0).                \tag{U18}
\]

For the fixed entrance compact, the earlier two-jump reference estimate
gives \(\beta_0(t_0)\geq c\,t_0^{d+2\sigma+2}\) for small t0, in its
declared normalization. That exact reference estimate is P11--P14's
input in
`mollification_relative_sign_path_equivalence.md`,
blob `5769a666ea8dd0ae5c56fc226b76b6c9ae0417be`,
reviewed at `d662cc0fd125bcf101d499e26033a43c634b999b`.
The reference estimate's hypotheses and constants remain in force.
The new point is the direct factor in (U18), not a new heat-kernel
lower bound.

Propagating the common submeasure by the common q-transition from t0
to T preserves its mass. This supplies a literal common terminal
phase component even if its terminal image is singular. No
phase-time entropy estimate has been reinterpreted as a terminal
density assertion.

## 6. Conditional source-paid action, with no Jensen debit

After the legitimate same-row source passage described in Section 7,
the retained curvature in (U10) also pays the ACTUAL action. From
\(x^2/(1+x^2)\leq x\), (U2) gives
\[
 \int|q-u|^2\nu(dw)
       \leq \frac{C}{e(t)F}\int D_+\nu(dw)
       \leq \frac{C}{e(t)c_R}\frac{\mathcal R}{F}.             \tag{U19}
\]

For \(t_0<T\), set \(m_0=(S(T-t_0))^\beta>0\).
The logarithmic jump chain rule applied to (U11), retaining its
nonnegative log dissipation, gives at EVERY bounded stopping restart
\(\tau\leq t_0\)
\[
 E_\tau\int_\tau^{t_0}\frac{\mathcal R}{F}\,dt
       \leq \beta\log\frac{M}{S(T-t_0)}
                        +\int_0^{t_0}(a_0+a_e)\,dt.
 \tag{U20}
\]
The lower endpoint is bounded by log m0 and the start by log M^beta.
Thus (U19) gives a conditional square-action budget using (U20) and
the preterminal minimum of e. There is no \(j/m_0\) term from an
independent smoothing/Jensen source.

One can use either (U18) or the separately proved conditional-action
inverse-overlap theorem, retaining whichever explicit bound is
stronger. Neither comparison is asserted to close the final gate.

## 7. The unsmoothed source passage and its exact scope

At a fixed original classical stage, the guarded capped F is continuous,
locally Lipschitz in time, and globally semiconcave and bounded in phase
on each compact preterminal interval. Its absolute fractional
second-difference source is locally integrable in phase-time for
sigma<2. This is the same BV/second-difference mechanism already used
for S8 and the guard source.

For the one-sided q, the finite perturbation
\((L_u-L_q)F\) is bounded on every preterminal interval by
\(2\|F\|_\infty\int\rho_t\nu\). At that fixed classical stage it is
continuous on compact phase-time sets: the centered differences and
the strictly positive denominator in (U2) are continuous, and the
fixed integrable bound (U7) permits dominated convergence.

The source can therefore be passed by smoothing the CONSTANT-row
distributional equation, treating this finite perturbation as its
actual explicit bounded source. On [delta,t0], (U16) bounds the
ACTUAL q occupation density, so local L1 convergence of the
semiconcave generators/source is sufficient. Full tails are bounded
before removing spatial cutoffs. The transport commutator of an
ordinary smoothing vanishes using the preterminal Lipschitz spatial
bound, or one may use a kinetic convolution.

In this passage the q-law is FIXED. It is not selected afresh from
each smoothed F, so there is no Pucci Jensen defect and no law/profile
switch. The finite perturbation's uniform convergence on compacts and
the density bound pay its passage. Then delta decreases to zero:
boundedness and continuity of F recover its entrance value, while
nonnegative reserves pass by Fatou. An independent detailed audit or
companion source-passage proof is required before using this paragraph
as a new black-box interface.

This source passage applies to the fixed guarded classical stages,
with their explicitly retained errors and the prescribed j-first
limits. It is not a new assertion that every arbitrary distributional
solution admits every martingale chain rule.

## 8. What remains after this improvement

The two colour laws now use the original guarded UNION envelope
directly. There is no auxiliary-copy colour identification or
observation-width choice. Opposite low envelope colours are still
separated by the fixed metric geometry; their full original receiving
gap supplies the same paid flip reserve.

The remaining sufficient criterion still compares honest
height/colour-retention losses, including the initial \((ST)^\beta\),
against an actual common mass such as (U18). The displayed reaction
and proposal constants depend on \(Q_0/(ST)\); metric stiffness must
also retain the native two-colour geometry. No parameter choice
satisfying that strict comparison has yet been proved.

The new result is therefore a direct, source-compatible,
semiconcavity-based actual law with quantitative preterminal density
and common-component estimates independent of any additional
regularisation precision. The target remains open.

