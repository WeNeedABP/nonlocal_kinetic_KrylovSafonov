# Variance bootstrap recovers nearly the additive Holder range

Date: 2026-11-03. Author: /root/communication, using /root's
profile-curvature Cauchy reduction after the first bootstrap.
Status: complete proper-class strengthening; independent audit requested.

This strengthens QHT/QHD under their SAME extra uniform quadratic
reference budget. The first regularity estimate makes the terminal
payoff fluctuate less than an arbitrary bounded test under the
reference. A likelihood-variance estimate then crosses the critical
velocity exponent sigma/2. After that, the original equation has a
bounded additive-reference forcing term.

For every
\[
                    0<\alpha<\frac{\sigma}{1+\sigma},
\]
the exact local target estimate holds in this proper class with
\[
 \boxed{\quad
 \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
 \le C(d,\sigma,\lambda,\Lambda,\alpha)
             (1+B^{3/2})(M+H).
 \quad}                                                \tag{VBA1}
\]
The endpoint alpha=sigma/(1+sigma) is not asserted. The original
unrestricted target still does not supply the coefficient budget B.

## VBA1. Hypotheses, fixed buffers and the first regularity bound

Use exactly QHT1:
\[
 \lambda\le k(t,x,v,w),a(t,w)\le\Lambda,\qquad
 k(t,x,v,w)=k(t,x,v,-w),\quad a(t,w)=a(t,-w),
\]
\[
          \int|k(t,x,v,w)-a(t,w)|^2\nu(dw)\le B
\]
almost everywhere in the original equation domain, with a independent
of x,v. Retain QHT's Borel repair, true-exit convention, essential M,H,
and classical stopped-test scope.

All steps below take place on finitely many FIXED nested buffers.
For example, write
\[
 \begin{array}{ll}
 C_0=(1/4,1)\times B_{3/4}\times B_{3/4},&
 C_1=(5/16,1)\times B_{11/16}\times B_{11/16},\\
 C_2=(3/8,1)\times B_{5/8}\times B_{5/8},&
 C_3=(7/16,1)\times B_{9/16}\times B_{9/16},\\
 C_4=(1/2,1)\times B_{1/2}\times B_{1/2}.&
 \end{array}                                           \tag{VBA2}
\]
QHT/QHD's proofs use only fixed positive distances from the equation
boundary. Choosing their cutoffs and intermediate comparison regions
between C_0 and the original domain gives their initial estimate on
C_0. This involves only structural changes of constants.

In particular, with
\[
                 A_0=C(1+\sqrt B)(M+H),
\]
\[
 |f(t,x,v)-f(t,x',v')|
 \le A_0\big[|x-x'|^{\sigma/[2(1+\sigma)]}
                         +|v-v'|^{\sigma/2}\big]       \tag{VBA3}
\]
on C_0 at equal times. No physical derivative of f is bounded by
assumption here; VBA3 is the already proved QHD estimate.

## VBA2. Likelihood variance, rather than only total variation

For a comparison from (t,z) over a short elapsed h, use QHT's exact
full-row law P=Z_h R. In the reference-to-original direction its
quadratic exponential calculation gives
\[
 E_R Z_h=1,\qquad E_R Z_h^2\le e^{C B h}.
\]
Thus, whenever Bh is below a structural constant,
\[
                        E_R(Z_h-1)^2\le C B h.        \tag{VBA4}
\]
This is a genuine L2 likelihood estimate, not a conclusion from
Pinsker alone.

For any bounded terminal payoff F and any deterministic scalar c,
\[
 E_PF-E_RF=E_R[(Z_h-1)(F-c)],
\]
so
\[
 |E_PF-E_RF|
 \le\sqrt{C B h}\,\big(E_R|F-c|^2\big)^{1/2}.         \tag{VBA5}
\]
Both expectations use the exact same reference endpoint. There is
no assertion that the original row after a source has become additive.

## VBA3. The critical truncated moment pays the original payoff variance

Choose one fixed interior phase cutoff G equal to f on a neighborhood
of C_0's phase set and bounded globally by M. Start in C_1, take h
below a structural constant, and let
\[
        z_{\rm bal}=(x-hv,v),\qquad
        F=G(t-h,X_h,V_h),\qquad
        c=f(t-h,z_{\rm bal}).
\]
The deterministic center lies in C_0. The reference endpoint leaves
C_0's phase interior with probability at most C h, by the fixed
margins and the full stable maximal estimate. This part costs C M^2 h.

Write L_r=V_r-v and
\[
                   Y_h=X_h-(x-hv)=-\int_0^hL_rdr.
\]
On the retained endpoint event, VBA3 bounds the squared payoff
difference by
\[
          C A_0^2\big(|Y_h|^{\sigma/(1+\sigma)}
                                  +|L_h|^\sigma\big),
\]
with the velocity power truncated at a fixed constant when needed.
The stable upper-row tail bound gives exactly
\[
 E_R\min(1,|L_h|^\sigma)\le C h\log(e/h).              \tag{VBA6}
\]
Indeed integrate min(1,C h r^(-sigma)) against
sigma r^(sigma-1) dr on 0<r<1, splitting at r comparable to
h^(1/sigma). This is a TRUNCATED critical moment; the full
sigma-th moment is not used.

Since p=sigma/(1+sigma)<min(1,sigma), the ordinary maximal p-moment
gives
\[
                 E_R|Y_h|^p\le C h^{p(1+1/\sigma)}=C h.
\]
Consequently
\[
                   E_R|F-c|^2\le C A_0^2 h\log(e/h). \tag{VBA7}
\]
The actual incoming ballistic motion was removed only in the
choice of the CONSTANT c. This is legitimate in VBA5 because
E_R(Z_h-1)=0; it is not a change of the PDE coordinates.

Combining the exact original stopped comparison with VBA5--7 gives
\[
 |f(t,z)-R_{t,h}G(t-h,\cdot)(z)|
 \le C(M+H)h+C\sqrt B\,A_0\,h\sqrt{\log(e/h)}
                                                               \tag{VBA8}
\]
when Bh is small. Every genuine original exit face has the same
O(Mh) bound as QHT5.

## VBA4. Cross the critical velocity exponent with a first-derivative argument

Set
\[
 \delta_1=\frac14+\frac12\min(1,1/\sigma),\qquad
 \beta_1=\delta_1\sigma.
\]
Then
\[
 \frac12<\delta_1<\min(1,1/\sigma),\qquad
                   \sigma/2<\beta_1<1.              \tag{VBA9}
\]
Since h sqrt(log(e/h))<=C h^(delta_1), VBA8 is an
O(A_1 h^(delta_1)) local approximation, where
\[
                        A_1=C(1+B)(M+H).             \tag{VBA10}
\]
If Bh is not small, the bounded terminal comparison costs at most
2M, and h is at least a structural multiple of B^(-1). Hence
2M<=C M B^(delta_1) h^(delta_1), also bounded by the right-hand
side of VBA10. Thus the approximation holds for all structurally
small h without a hidden B-dependent lower scale.

QHD was stated for delta<=1/2, but its FIRST-derivative proof works
unchanged whenever
\[
                         0<\delta<\min(1,1/\sigma).
\]
These are exactly the two requirements used there: choose a
weighted derivative exponent p with delta sigma<p<sigma,
and have delta<1/sigma so the velocity dyadic derivative sum
has a strictly subunit Holder exponent. Both hold for delta_1.

Apply that proof to the fixed extension G, using C_1 as the local
error region and C_2 as the retained region. The reference is the
SAME additive evolution on every adjacent time interval. It gives,
uniformly on C_2 at equal t,x,
\[
                |f(t,x,v)-f(t,x,v')|
                          \le C A_1 |v-v'|^{\beta_1}. \tag{VBA11}
\]
Only this velocity conclusion is needed in the next step. No
second-velocity derivative bound or differentiability of the
original coefficient has been used.

## VBA5. The original equation now has bounded additive forcing

For bases in C_3 and |w|<=1/32, both v+w and v-w belong to C_2's
velocity interior. Thus VBA11 gives
\[
              |\delta_w^2f(t,x,v)|\le C A_1 |w|^{\beta_1}.
\]
For larger marks, the ORIGINAL bounded exterior velocity values
give |delta_w^2 f|<=4M. Therefore
\[
 \int|\delta_w^2 f(t,x,v)|^2\nu(dw)
       \le C(A_1^2+M^2),                             \tag{VBA12}
\]
because 2 beta_1>sigma. The constant contains the fixed positive
gap 2 beta_1-sigma, which depends only on sigma.

Evenness and Cauchy--Schwarz now yield, almost everywhere on C_3,
\[
 \begin{split}
 |(L_k-L_a)f|
 &=\frac12\left|\int\delta_w^2 f\,[k-a]\,\nu(dw)\right|\\
 &\le\frac12\sqrt B
                 \left(\int|\delta_w^2f|^2d\nu\right)^{1/2}\\
 &\le C\sqrt B(1+B)(M+H).
 \end{split}                                         \tag{VBA13}
\]
This uses the ORIGINAL f at the base and all its original exterior
velocity values. The large-mark contribution is paid explicitly;
no global regularity or alternative terminal profile is inserted.

Consequently the exact original equation becomes, on C_3,
\[
       \partial_t f+v\cdot\nabla_x f=L_a f+\widetilde h,
\quad
 \|\widetilde h\|_\infty
       \le C(1+B^{3/2})(M+H)=:\widetilde A.            \tag{VBA14}
\]
The forcing is an essential bound. The equation need only hold
almost everywhere for the next additive comparison, whose
occupation density pays it. This is an ADDITIVE-reference
equation for the same classical solution, not a new solution.

## VBA6. Local additive bounded forcing gives every subendpoint exponent

Here is the needed local analytic statement, including the velocity
regularity above order one.

Suppose a bounded classical local u satisfies
\[
       \partial_tu+v\cdot\nabla_xu=L_a u+g,\qquad
                         \|g\|_\infty\le H_a,
\]
with the measurable even additive reference a and bounded original
exterior velocities. Between any two fixed nested interior cylinders,
the own-exit additive stopped comparison gives
\[
             |u(t,z)-R_{t,h}G_a(t-h,\cdot)(z)|
                            \le C(M+H_a)h.           \tag{VBA15}
\]
The cutoff tail and all true exits are paid exactly as in QHT5
with P=R. No global equation is assumed.

Fix 0<delta<1 with beta=delta sigma not equal to one, and put
a_x=delta sigma/(1+sigma). Since h<=h^delta, VBA15 is the
local approximation with amplitude A=C(M+H_a).

The QHD weighted density estimate extends to EACH fixed derivative
order: the small-mark density is uniformly Schwartz, and convolution
with the compound-Poisson endpoint of finite p-moment pays
\[
                 \int(1+|y|^p)|D^j p(y)|dy\le C_{p,j},
                              \qquad 0<p<sigma.
\]
Choose delta sigma<p<sigma. The same local/global error split
therefore gives for each dyadic difference D_h=F_h-F_(2h),
\[
 \|D_h\|_\infty\le C A h^\delta,\quad
 \|\nabla_vD_h\|_\infty\le C A h^{\delta-1/\sigma},
\]
\[
 \|D^2_{vv}D_h\|_\infty\le C A h^{\delta-2/\sigma},
 \qquad
 \|\nabla_xD_h\|_\infty\le C A h^{\delta-1-1/\sigma}.
                                                               \tag{VBA16}
\]
The initial-state velocity second derivative includes the induced
position translations; every term has exactly h^(-2/sigma) scaling.
The estimate uses derivatives of the additive kernel only.

The x dyadic sum gives C_x^(a_x). If beta<1, QHD's first-derivative
sum gives C_v^beta. If 1<beta<2, the series of velocity gradients
converges uniformly because delta-1/sigma>0. Its differences are
estimated by
\[
 C A\min\big(h^{\delta-1/\sigma},
                  r h^{\delta-2/\sigma}\big).
\]
Splitting at h comparable to r^sigma gives
\[
                    \|\nabla_vu\|_{C_v^{\beta-1}}\le C A.
                                                               \tag{VBA17}
\]
Thus the actual classical velocity derivative has a structural
bound; it was not assumed to have one.

For time comparison choose a further smooth interior cutoff H_a^*
of u, agreeing with u near the retained cylinder. The just-proved
local x/velocity norms make this extension globally C_x^(a_x)
and C_v^beta, with norm at most C A. Repeating VBA15 with this
cutoff is legal and retains its true exit/tail bounds.

At the reference endpoint, first compare the noisy position with
the kinetic center at the SAME final velocity. This costs
C A h^(a_x(1+1/sigma))=C A h^delta.
For beta<1 the velocity Holder bound costs C A h^(beta/sigma).
For beta>1, necessarily sigma>1: the reference velocity increment
has a finite mean and its mean is exactly zero by evenness.
Taylor's linear velocity term therefore cancels in expectation.
Its global C_v^(1,beta-1) remainder costs
C A E|V_h-v|^beta<=C A h^delta, since beta<sigma.

Finally, moving the deterministic kinetic center back to the
original x costs C A h^(a_x). This ballistic term is retained.
The true exit complement costs C M h. Hence the full Euclidean
time-space Holder exponent is a_x.

Given any alpha<sigma/(1+sigma), choose delta<1 with
a_x>alpha and delta sigma not equal to one. The stronger a_x
estimate implies the desired alpha estimate on the bounded
retained cylinder. No critical integer or endpoint claim is needed.

## VBA7. Apply the additive lemma to the exact original solution

Use VBA14 on C_3 and the local additive conclusion of VBA6 on
C_4. Its forcing bound is at most
C(1+B^(3/2))(M+H). This proves VBA1.

The finite nested buffers in VBA2 leave positive room for every
cutoff, kinetic center, dyadic comparison and time endpoint.
All constants depend on structural data and the chosen alpha;
none depends on an uncontrolled derivative of the individual
classical solution.

## VBA8. Limits of the conclusion

The additional uniform per-phase quadratic budget is still essential
to THIS theorem. It is used first in the exact likelihood and finally
in the pointwise Cauchy estimate VBA13. Neither step is justified
by the original target's ellipticity alone.

For a reference-Kato budget with unbounded b, VBA13 would instead
give a forcing bounded by C sqrt(b). Its reference occupation can
be paid by Cauchy in time, but reaching the strict velocity exponent
requires its own finite bootstrap. No such stronger Kato conclusion
is silently included in VBA1.

The result proves nearly the additive local Holder range for a
proper coefficient class, with an explicit larger B-dependent
constant. It is not a resolution or counterexample for Target v1.

## Dependency ledger

* QHT: root_quadratic_reference_classical_holder.md,
  a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5.
* QHD: root_local_dyadic_additive_holder_upgrade.md,
  d9d72ba92d94f6f17b1a8e6c1a011084a4dd6b5c.
* Independent QHD audit:
  communication_audit_local_dyadic_holder_upgrade.md,
  35f027907982adedd9eb6819b9b4f70c42a2426a.
* KQH: communication_reference_kato_quadratic_holder.md,
  e73a5d4ce6ca4801ca17d75a5edf3389830396ff — only for the
  separately stated limitation in VBA8; VBA1 uses uniform B.

