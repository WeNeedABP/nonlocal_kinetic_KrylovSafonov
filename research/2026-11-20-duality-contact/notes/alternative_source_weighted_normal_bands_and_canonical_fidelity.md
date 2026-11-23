# SWB35 — Source-weighted normal bands and canonical label fidelity

20 November 2026. Author: /root/duality_alternative.
**Auxiliary theorem; independent audit requested.** The unrestricted
target remains open. This note adds a source weight to NMB35's normal
switching estimate. The source is the actual reserve of the potential
being tested, including PMC35's regularized canonical reserve. No source
is assigned to a losing restricted branch.

Inputs read in full: NMC35
`original_canonical_normal_positive_matrix_current.md`,
`a184897d6fc9dd7f61f0823978ad869e63374a71`;
NMB35 `root_normal_switching_band_and_fixed_parameter_fidelity.md`,
`2339837c801c8244b80ff25ff1ea2307806bf86e`;
PSG35 `d000eb391a68dcee61451c8b890d65a3ed7a6863`;
PMC35 `62ec4115bbf6a9e50a6257fb60ce583418dcdf01`
and its audit `8e510d4ba0c5ca217a0a346df4b6dd079b68ac81`.
The new point is to apply NMC to the SUM of two admissible convex
potentials. Positivity then pays a cross source--Hessian product.

## 1. Local assumptions and the actual cutoff budget

Let \(p\in\mathbb R^m\), let \(B\) be a fixed matrix with trace zero, and put
\[
 {\cal D}=\partial_t-(B^Tp)\cdot\nabla_p .
 \tag{SW1}
\]
The kinetic application has \(m=2d\), \(B(x,v)=(v,0)\). An additional
parameter can be included as an extra normal coordinate with zero row
and column in \(B\).

Work on nested interior time/normal patches. All cutoffs below have
support in one fixed enlarged patch. Call \(u\) admissible if it is
locally Lipschitz at each finite native stage, convex in \(p\), and has
uniform bounds
\[
 |u|\le M_0,\qquad |\nabla_pu|\le M_1,\qquad {\cal D}u\le C_u
 \quad\hbox{a.e.}
 \tag{SW2}
\]
The constants, rather than a two-sided time Lipschitz constant, are
uniform in a sequence of stages. Set
\[
 R_u=C_u-{\cal D}u\ge0.
 \tag{SW3}
\]
A fixed larger choice of \(C_u\) is allowed, but the same choice is used
when identifying a later physical reserve.

The local integral of \(R_u\) is bounded by (SW2) and the nested patch.
For example, in the coordinates
\(\pi=e^{tB^T}p\), \({\cal D}\) is \(\partial_t\); subtracting \(C_ut\)
makes the bounded potential nonincreasing. Its time variation on an
interior interval is bounded by its endpoint oscillation plus the
linear allowance. Integrating in \(\pi\), whose Jacobian is one, proves
the claimed local \(L^1\) bound. This argument does not bound \(R_u\)
pointwise.

Let \(\rho(t,p)=\rho_0(e^{tB^T}p)\ge0\), with smooth compact
\(\rho_0\), so \({\cal D}\rho=0\). Choose \(\rho\) bounded below by a
positive constant on the desired inner patch and supported inside the
enlarged patch for the whole time interval. Choose a nonnegative smooth
time cutoff \(\chi\), equal to one on the desired inner interval.

For a smooth admissible potential \(w\), write
\(Z=\nabla_pw\), \(H=D_p^2w\), and \(R_w=C_w-{\cal D}w\).
Differentiation gives
\[
 {\cal D}Z=BZ-\nabla_pR_w.
 \tag{SW4}
\]
Integration of \({\cal D}(\chi\rho|Z|^2/2)\) gives exactly
\[
 \begin{split}
 \int \chi\rho R_w\,\operatorname{tr}H
 ={}&-\int \chi'\rho\,|Z|^2/2
     -\int \chi\rho\,Z\cdot BZ\\
    &-\int\chi R_w\nabla_p\rho\cdot Z.
 \end{split}
 \tag{SW5}
\]
All integrals here and below include \(dt\,dp\), unless indicated
otherwise. In particular
\[
 \int\chi\rho R_w\,\operatorname{tr}H
 \le C_{\chi,\rho,B,M_1}
       \left(1+\int_{\text{enlarged patch}}R_w\right).
 \tag{SW6}
\]
The time cutoff and normal cutoff terms in (SW5) are genuine. Neither
has been set to zero or replaced by a formal boundary cancellation.

## 2. A cross source--Hessian estimate

Let \(u,h\) both satisfy (SW2), with possibly different fixed upper
constants. Then \(w=u+h\) is admissible with
\[
 C_w=C_u+C_h,\qquad R_w=R_u+R_h,\qquad
 D_p^2w=D_p^2u+D_p^2h .
 \tag{SW7}
\]
All four factors in the expansion of
\((R_u+R_h)\operatorname{tr}(D_p^2u+D_p^2h)\) are nonnegative.
Equations (SW5)--(SW6) therefore imply, in the smooth case,
\[
 \int_{\text{inner patch}} R_u\,\operatorname{tr}D_p^2h
 \le C.
 \tag{SW8}
\]
This is a cross estimate: its source need not belong to the same
potential as its Hessian.

For the nonsmooth case, the meaning needed here is
\[
 \int_{\text{inner patch}}R_u\,
           \operatorname{tr}(D_p^2h)_{\rm ac}\le C,
 \tag{SW9}
\]
where the absolutely continuous normal Hessian density is taken with
respect to \(dt\,dp\). No product of an \(L^1\) source with an arbitrary
singular Hessian measure is asserted.

Here is a regularization proof of this precise statement. Transform
\(u,h\) to \((t,\pi)\) as above and convolve both with the SAME positive
smooth compact space-time approximate identity. Transform back. Their
normal convexity and the upper bounds for \({\cal D}\) are preserved
exactly. Their sources converge almost everywhere to \(R_u,R_h\).
Their normal Hessian densities converge almost everywhere to the
absolutely continuous Hessian densities: the normal Hessians are
locally finite matrix measures, and approximate identities converge
almost everywhere to their Radon--Nikodym densities. The smooth
linear changes of normal coordinates only conjugate these matrices;
their coefficients converge locally uniformly as the convolution
radius tends to zero. The uniform local Hessian masses follow from
the normal slope bounds. Apply (SW8) to the regularized functions on
a slightly smaller patch and then Fatou to the nonnegative integrand.
This proves (SW9). It also explains why an unbounded source/Hessian
product cannot be passed merely by weak convergence.

All bounds remain valid after integration over additional finite
base parameters whenever their constants and patches are uniform.

## 3. An admissible switching test using the original dual

Use the native plateau construction PSG35 and the restricted branches
of NMB35. On a fixed enlarged normal/parameter patch,
\[
 \Phi(t,p,\eta)=
       \max\{f_0(t,p),\,f_1(t,p)-\delta\eta\},
 \qquad \delta>0.
 \tag{SW10}
\]
The branch functions are convex in \(p\), uniformly bounded and
Lipschitz on the patch. At almost every \(p\), their gradients are
the two retained genuine candidate contacts, so
\[
 |\nabla_p(f_0-f_1)|\ge\Delta>0.
 \tag{SW11}
\]
The all-contact height and location bounds supply the SAME \(\Delta\)
over time, the native stages, and the declared other feature parameters.
If one branch is absent, the fidelity statements below are immediate.

The actual dual \(\Phi(\cdot,\cdot,\eta)\) is admissible uniformly over
the enlarged parameter interval, in particular
\[
 {\cal D}\Phi(\cdot,\cdot,\eta)\le C_0 .
 \tag{SW12}
\]
No separate assertion about \({\cal D}f_i\) at a losing branch is
needed or made.

Fix \(\eta_0\) in a smaller interval. Take an even nonnegative smooth
probability density \(\kappa\), supported in \([-2,2]\), positive and
bounded below on \([-1,1]\). For sufficiently small \(r>0\), so that
\(\eta_0+(r/\delta)[-2,2]\) is inside the enlarged interval, define
\[
 h_r(t,p)=
   \int\kappa(s)\,
          \Phi(t,p,\eta_0+(r/\delta)s)\,ds.
 \tag{SW13}
\]
This is an average of ORIGINAL admissible duals. Thus it is admissible,
its value/slope bounds are independent of \(r\), and
\({\cal D}h_r\le C_0\) exactly.

Put
\[
 g=f_0-f_1+\delta\eta_0,\qquad
 F_r(a)=\int\kappa(s)(a+rs)_+\,ds.
\]
The evenness and zero mean of \(\kappa\) imply
\[
 h_r=f_1-\delta\eta_0+F_r(g),\qquad
 F_r''(a)=r^{-1}\kappa(a/r).
 \tag{SW14}
\]
At almost every normal point both branches have their Alexandrov
second derivatives. At such points the ordinary density chain rule
gives
\[
 (D_p^2h_r)_{\rm ac}
 =F_r'(g)(D_p^2f_0)_{\rm ac}
 +(1-F_r'(g))(D_p^2f_1)_{\rm ac}
 +F_r''(g)\nabla_pg\otimes\nabla_pg.
 \tag{SW15}
\]
All terms are positive semidefinite. This formula can equally be
obtained by convex phase mollification followed by the usual local
density limit; no time derivative of a restricted branch enters it.
Consequently
\[
 \operatorname{tr}(D_p^2h_r)_{\rm ac}
 \ge {c_\kappa\over r}|\nabla_pg|^2\,1_{\{|g|<r\}}.
 \tag{SW16}
\]

## 4. The source-weighted switching-band theorem

Let \(u(t,p)\) be ANY other admissible convex potential on the same
enlarged patch, with its own actual reserve \(R_u=C_u-{\cal D}u\).
Apply (SW9) to \(u,h_r\). It proves
\[
 \int_{\text{inner patch}}
          R_u\,1_{\{|f_0-f_1+\delta\eta_0|<r\}}\,
                         |\nabla_p(f_0-f_1)|^2
 \le C r .
 \tag{SW17}
\]
By (SW11),
\[
 \boxed{\displaystyle
 \int_{\text{inner patch}}
 R_u\,1_{\{|f_0-f_1+\delta\eta_0|<r\}}
 \le {C r\over\Delta^2}.}
 \tag{SW18}
\]
The constant depends on the enlarged patch, cutoff margins, uniform
potential/slope bounds and upper source constants. It does not depend
on \(r\), the native stage, or \(\eta_0\) in its fixed smaller interval.

This is a time-integrated, fixed-parameter theorem. It does not assert
the same bound at each individual physical time. Additional base
parameters may be integrated as in Section 2.

In particular \(u\) may be the original \(\Phi(\eta_0)\), or PMC35's
regularized \(\Phi_e(\eta_0)\). In the latter case the weight is EXACTLY
\[
 R_e=C-{\cal D}\Phi_e
       =(C+Y\Gamma_e)(t,\nabla_p\Phi_e,\eta_0).
 \tag{SW19}
\]
The right equality is the actual Legendre transport identity. No
observation of an old reserve and no source assigned to an old contact
is substituted for (SW19).

## 5. Source-weighted fixed-parameter fidelity on PMC's own carrier

Let \(\Psi(t,p,\eta)\) be an admissible convex approximate dual, convex
also in \(\eta\), with slopes in \([-\delta,0]\), and suppose
\[
 |\Psi-\Phi|\le\varepsilon
 \tag{SW20}
\]
on the enlarged normal/parameter patch. Its upper source bound is
uniform. At a fixed \(\eta_0\) where its parameter derivative is
defined for almost every \((t,p)\), set
\[
 b_\Psi=-\Psi_\eta/\delta\in[0,1],\qquad
 I=1_{\{f_1-\delta\eta_0>f_0\}},\qquad
 a=|f_0-f_1+\delta\eta_0|.
\]
For a fixed \(L>0\) smaller than the available parameter margin times
\(\delta\), the convex secant proof in NMB35 gives pointwise
\[
 |b_\Psi-I|
       \le \min\{1,C\varepsilon/\min(a,L)\}.
 \tag{SW21}
\]
The old switching set has zero Lebesgue measure by NMB35 and also zero
\(R_\Psi\,dt\,dp\) measure by (SW18).

Multiply (SW21) by \(R_\Psi\). The innermost band \(a<\varepsilon\)
costs \(C\varepsilon/\Delta^2\) by (SW18). On the dyadic shell
\(\varepsilon2^j\le a<\varepsilon2^{j+1}<L\), (SW18) bounds its
source mass by \(C\varepsilon2^{j+1}/\Delta^2\), whereas (SW21) is
at most \(C2^{-j}\). Thus each shell costs \(C\varepsilon\). The
region \(a\ge L\) costs at most
\(C\varepsilon L^{-1}\int R_\Psi\), already bounded in Section 1.
Increasing a harmless constant covers the last partial shell.
Therefore
\[
 \boxed{\displaystyle
 \int_{\text{inner patch}}R_\Psi\,|b_\Psi-I|
 \le C\varepsilon[1+\log(L/\varepsilon)] .}
 \tag{SW22}
\]
Since \(I\) is binary,
\[
 \int R_\Psi b_\Psi(1-b_\Psi)
 \le C\varepsilon[1+\log(L/\varepsilon)].
 \tag{SW23}
\]
All constants are uniform at the fixed parameter in its smaller
interval. If \(\Psi\) is smoothly regularized in \(\eta\), the derivative
exists at EVERY such parameter; otherwise the stated almost-everywhere
qualification remains.

For PMC35, take \(\Psi=\Phi_e\), \(\varepsilon=Ce\), and the same
constant \(C\) in (SW19). This gives
\[
 \int R_e\,b_e(1-b_e)\,dt\,dp
                 \le C e[1+|\log e|].
 \tag{SW24}
\]
Write \(m_e=\det D_z^2\Gamma_e\). On a physical compact whose full
normal preimages lie in the declared inner patch, the smooth proper
change of variables \(p=\nabla_z\Gamma_e\), \(dp=m_e\,dz\), proves
\[
 \boxed{\displaystyle
 \int (C+Y\Gamma_e)\,b_e(1-b_e)\,m_e\,dt\,dz
                 \le C e[1+|\log e|].}
 \tag{SW25}
\]
This uses the new OWN canonical carrier of \(\Gamma_e\). The binary
reference in (SW22) is the old normal label; no assertion that its
value equals the original physical field at the new regularized
contact is needed for the variance estimate (SW25).

## 6. A source-weighted convex-gradient stability corollary

A related useful consequence does not require separated labels.
Let \(u,v\) be admissible convex potentials and suppose
\[
 \|u-v\|_{L^\infty}\le\varepsilon,\qquad 0<\varepsilon<1
 \tag{SW26}
\]
on the enlarged patch. Define
\[
 h=\varepsilon\log(e^{u/\varepsilon}+e^{v/\varepsilon}).
\]
Its value and slopes are uniformly bounded. Its transport derivative
is a convex combination of \({\cal D}u,{\cal D}v\), so it is admissible
with upper constant \(\max(C_u,C_v)\). At ordinary Hessian density
points,
\[
 (D_p^2h)_{\rm ac}
 \ge {c\over\varepsilon}
        \nabla_p(u-v)\otimes\nabla_p(u-v),
 \tag{SW27}
\]
because (SW26) keeps the two softmax weights uniformly away from zero.
Apply (SW9) first with source \(R_u\), then with source \(R_v\):
\[
 \boxed{\displaystyle
 \int_{\text{inner patch}}(R_u+R_v)
                    |\nabla_pu-\nabla_pv|^2\le C\varepsilon .}
 \tag{SW28}
\]
If the potentials are jointly convex in phase normals and extra
parameters with bounded slopes, the same proof applies to the
augmented normal variables, with zero transport drift in the added
coordinates. This is a local source-weighted gradient estimate. It
does not identify a singular Hessian-weighted current.

## 7. The remaining face-source issue

Equation (SW18) is stronger than unweighted band volume. In particular
an arbitrary \(L^1\) reserve cannot now be placed on progressively
thinner bands while preserving all the admissible convex-potential
structure.

Nevertheless,
\[
 r^{-1}\int_{\{|g|<r\}}R_u
\]
is only bounded, not proved to vanish. A rescaled Hessian of size
\(1/r\) on that band can therefore retain an order-one source-weighted
face current. The original NMC matrix trace bound is entirely
consistent with this.

Likewise the source-weighted variance (SW25) does NOT eliminate PMC's
exact parameter flux
\[
 \delta^{-1}\partial_\eta(R_e m_e).
\]
It controls the undifferentiated mass weighted by \(b_e(1-b_e)\).
The entropy equation also contains a parameter derivative and an
off-contact Hessian contribution. Removing the constant cofactor
gauge, or proving a cancellation of signed branch transfers, is a
separate obligation. LFB35's exact face/end-point balance has not been
contradicted or bypassed.

**Executable continuation.** Use (SW22)--(SW28) in the exact PMC
coloured current, first cancelling its null constant-cofactor gauge.
Determine whether the remaining branch-difference source can be
controlled without losing the positive physical diffusion floor, and
retain every real parameter boundary term. The present note does not
claim that final step or the target theorem.
