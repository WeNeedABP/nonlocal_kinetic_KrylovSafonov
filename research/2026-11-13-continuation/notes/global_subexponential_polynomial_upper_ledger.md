# Global one-sided polynomial ledger for the subexponential weighted law

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **SPC-G**, version 1, addendum to SPC.
Status: global upper-current interface at every finite degree; independent
audit requested. Polynomial transport remains the unresolved obligation.

This repairs the global upper-ledger passage left open by SPC without
claiming absolute integrability of its separately divergent physical
pieces. The exact local expression is combined before taking cutoffs.
The favorable receiving terms then pass by monotone convergence.

## 1. The actual weighted population and one fixed observation

Use SPC v1 1e1b06e24fc87de902e1325ee228a517ba72051d, with
\(g(v)=e^{-\langle v\rangle^\beta}\), 0<beta<1, in ONE fixed dimension.
At a fixed GSM classical stage let q be the original smooth even row.
Start from the same genuine original first-product births
\[
 B_s^{orig}(dx,dv,di)=m_{s,i}(dx)r_0(v)dv,\quad a<s<b.
\]
Here r0 is the actual original receiver, fixed in s,x,i; it need not equal
any artificial observation receiver. Let Q^orig_(s,t) denote the complete
original q continuation, retaining all later jumps and true native exits.
Set
\[
 M_t=\int_a^{\min(t,b)} B_s^{orig}Q^{orig}_{s,t}\,ds,\qquad
 \widetilde M_t=(g/a_0)M_t,\qquad a_0=\int r_0g>0.
 \tag{G1}
\]
Birth time S is latent. All components in M_t use the SAME actual
physical time t, as in HBA. The literal weighted birth source is
\[
 \widetilde B_t(dx,dv,di)=m_{t,i}(dx)\eta_g(v)dv,\qquad
 \eta_g(v)=r_0(v)g(v)/a_0.
\]
Its color masses and spatial birth measures are unchanged.

The exact forward equation is
\[
 \partial_t\widetilde M
   =(v\cdot\nabla_x+L_Q)^*\widetilde M
      +{\cal V}\widetilde M+1_{(a,b)}(t)\widetilde B_t,
 \quad Q=qg_+/g,\quad {\cal V}=L_qg/g.
 \tag{G2}
\]
This equation has a reaction; it is NOT the conservative natural law.

Choose a fixed positive smooth artificial receiver rho with all
polynomial moments and bounded logarithmic gradient; for example
\(\rho(y)=c e^{-\langle y\rangle}\). Fix independent
Y~rho, Z~N(0,Id), a positive epsilon, and a positive tau strip. For
\(t=T-\tau\) observe
\[
 O=X_t+\tau Y+\epsilon Z,\qquad D=V_t-Y .
 \tag{G3}
\]
The epsilon Gaussian is held fixed along tau. All conditional expectations
below use the finite positive measure \(\widetilde M_t\) and this actual
observation. Conditional probabilities are normalized by the output mass.

Let p_N(O,D) be the degree-at-most-N conditional least-squares predictor
of I, \(R_N=I-p_N\), and
\[
 E_N(\tau)=E_{\widetilde M_t}R_N^2 .
\]
Its conditional Gram matrix is strictly positive. Indeed each parent
phase contributes the positive joint kernel
\(\rho(v-d)\varphi_\epsilon(o-x-\tau(v-d))\); no rank assumption about
the actual parent measure is required. On compact output sets and
compact t>a, tau>0 strips, its inverse and the finite coefficient
vectors are locally bounded. The zero-mass initial boundary t=a is
handled by passage from t>a.

## 2. All endpoint moments and the global transport integrability

For every finite k,
\[
 \sup_t\int |v|^k\,d\widetilde M_t
 \le a_0^{-1}\sup_v(|v|^k g(v))\,\sup_t M_t(1)<\infty.
 \tag{G4}
\]
All moments of D under the observation are therefore finite, uniformly
on the fixed physical strip. This assertion uses only endpoint moments,
not high moments of the original unweighted incoming velocity.

PGRS's conditional Gaussian-mixture argument applies to rho because
its logarithmic gradient is bounded. Explicitly, conditional on
(O,X,V), Y has density proportional to
\[
 \rho(y)e^{-|y-(O-X)/\tau|^2/(2r^2)},\qquad r=\epsilon/\tau .
\]
On a fixed positive tau strip r stays in a compact positive interval.
The rescaling \(y=(O-X)/\tau+rz\) compares this density with the two
fixed Gaussian weights \(e^{-|z|^2/2\pm C|z|}\), up to uniform
normalizing constants. Finite-dimensional norm equivalence then
gives, for every degree-N polynomial P,
\[
 E[|\partial_D^\gamma P|^2\mid O]
        \le C_{N,r}E[P^2\mid O].
 \tag{G5}
\]
The constants need not be uniform in N or epsilon. Mixture over the
actual (X,V) preserves G5. Taylor's formula at zero and Cauchy--Schwarz
give the coefficient estimate
\[
 \|\operatorname{coeff}P\|^2
 \le C_{N,r}\{1+E[|D|^{2N}\mid O]\}E[P^2\mid O].
 \tag{G6}
\]
For p_N the last factor is at most E[I^2|O]<=1.

The exact bounded-score identity also applies unchanged:
\[
 \nabla_O p_N-\tau^{-1}\nabla_Dp_N
       =h_N:=\Pi_N(R_N S^\rho),\qquad
 S^\rho=\tau^{-1}\nabla\log\rho(Y),
 \tag{G7}
\]
\[
 E[|h_N|^2\mid O]\le C\tau^{-2}E[R_N^2\mid O].
\]
It follows from G4--G7, using conditional Jensen before integration,
that on each fixed positive strip
\[
 E[|D|R_N^2]<\infty,\quad
 E[|D|^2|h_N|^2]<\infty,\quad
 {\cal T}_N:=2E[R_ND\cdot h_N]\in L^1(d\tau).
 \tag{G8}
\]
A sufficient moment order is 4N+2, available by G4 for EVERY finite N
in this same dimension. The constants in these legality estimates
may depend on N and epsilon. They are not coefficients in the
structural upper-current estimate below.

The polynomial part \(\tau^{-1}D\cdot\nabla_Dp_N\) has degree at most
N and is orthogonal to R_N. Thus G8 is the actual full transport term,
not an estimate with an omitted spatial derivative.

## 3. Local exact envelope and the combined physical action

Choose smooth cutoffs 0<=chi_R<=1, increasing to one, supported in
|O|<=2R, equal to one on |O|<=R, with
\(|\nabla\chi_R|\le C/R\). Put \(E_N^R=E[\chi_R(O)R_N^2]\).

At this output localization the predictor coefficients are bounded.
For fixed Y and O, the original physical test
\[
 v\longmapsto g(v)[I-p_N(O,v-Y)]^2
\]
has bounded value and bounded first two v derivatives, with a bound
that grows only polynomially in Y. Therefore its COMPLETE original
generator L_q is absolutely bounded by that same polynomial in Y,
uniformly in the incoming v. The artificial rho has all moments.
This justifies the local original-generator action directly.

The local moment matrices are differentiable/absolutely continuous in
tau by the original generator formula and the true source G2. Spatial
Gaussian smoothing supplies their O derivatives. Differentiating the
quadratic minimum gives the envelope identity: derivatives of predictor
coefficients vanish against the conditional residual normal equations.

Physical velocity jumps leave O fixed in G3: Y and the current X are
held fixed at the jump. Consequently the velocity generator does not
differentiate chi_R. The explicit tau derivative of O and the reversed
physical transport combine into -D, giving the sole output boundary
term
\[
 {\cal B}_R=-E[R_N^2 D\cdot\nabla\chi_R(O)].
 \tag{G9}
\]
Thus, in its local integrated/distributional sense,
\[
 \begin{split}
 (E_N^R)'={}&2E[\chi_R R_ND\cdot h_N]+{\cal B}_R\\
 &+E_{\widetilde M_t}\!\left[
 \chi_R\{-g(V)^{-1}L_q[g(I-P)^2](V)\}\right]\\
 &-1_{(a,b)}(t)E_{\widetilde B_t}
           [\chi_R(O)(I-p_N(O,D))^2],
 \end{split}
 \tag{G10}
\]
where in the physical line \(P(v)=p_N(O,v-Y)\) is frozen as indicated.
The source observation uses the SAME current predictor, Y, and Z.
No ratio of the source measure to the current population is assumed.

The braces in G10 must remain combined. There is no assertion here
that its formal pieces involving full Gamma or the unbounded reaction
are separately integrable globally.

## 4. Apply SPC before removing the output cutoff

Define the full favorable forms
\[
 {\cal D}_{N,sm}
   =E_{\widetilde M_t}\int_{|w|\le1}Q(V,w)
           |p_N(O,D+w)-p_N(O,D)|^2\nu(dw),
\]
\[
 {\cal R}_{N,lg}
   =E_{\widetilde M_t}\int_{|w|>1}Q(V,w)
           |I-p_N(O,D+w)|^2\nu(dw),
\]
and the literal birth loss
\[
 {\cal S}_{N,T}
     =E_{\widetilde B_t}|I-p_N(O,D)|^2 .
\]
They are nonnegative, and may initially be defined by monotone truncation.

Apply SPC9 pointwise to G10. With ONE constant C independent of N,
\[
 (E_N^R)'
 \le C E_N^R+2E[\chi_RR_ND\cdot h_N]+{\cal B}_R
       -\tfrac12{\cal D}_{N,sm}^{R}
       -\tfrac12{\cal R}_{N,lg}^{R}
       -1_{(a,b)}(t){\cal S}_{N,T}^{R}.
 \tag{G11}
\]
Every superscript R means the exact nonnegative form with chi_R(O).

Integrate G11 between any two positive tau endpoints with t>a.
The risk endpoints converge by domination, the transport by G8, and
\[
 \int|{\cal B}_R|d\tau
       \le C R^{-1}\int E[|D|R_N^2]d\tau\longrightarrow0 .
\]
Each of the three negative forms increases as R increases.
Move those forms to the LEFT before passing to the limit.
Monotone convergence now gives
\[
 \boxed{\quad
 E_N(\tau_2)-E_N(\tau_1)
 +\frac12\int_{\tau_1}^{\tau_2}
                 ({\cal D}_{N,sm}+{\cal R}_{N,lg})d\tau
 +\int_{\tau_1}^{\tau_2}
             1_{(a,b)}(T-\tau){\cal S}_{N,T}d\tau
 \le\int_{\tau_1}^{\tau_2}(C E_N+{\cal T}_N)d\tau .
 \quad}
 \tag{G12}
\]
All terms on the right and the two risk faces are finite by G4--G8.
Therefore G12 ITSELF forces local spacetime finiteness of the retained
negative forms. No incoming-g cancellation estimate for their
coefficients was inserted as a premise.

This is a global UPPER ledger. It does not certify an absolutely
integrable global identity for the individually split full physical
terms. In particular it does not prove that
\(\int|{\cal V}|R_N^2\), the full \(\int\Gamma_Qp_N\), or the full
\(\int|R_NL_Qp_N|\) is finite under the nonconservative weighted law.

If the true birth intensity has its established uniform finite mass
bound, then M_t(1)<=C(t-a) as t decreases to a. G4 and G8 have the
same vanishing mass factor. Since \(E_N\le\widetilde M_t(1)/4\),
one may also pass to t=a, where E_N=0. This is exactly HBA's
favorable source-boundary geometry.

## 5. Degree-uniform faces and the remaining transport obligation

SPC19 gives
\(\widetilde M_t\le C\) times the old conservative Student endpoint
mixture. Consequently the SAME ordinary theta_alpha has linear
integrated native fidelity under \(\widetilde M_t\). With
epsilon<=tau_min, the displacement \(\tau Y+\epsilon Z\) has
all required fixed positive moments at scale tau. The original
LFB/HBA separated-level classifier therefore proves
\[
 \int_{z_0}^{\min(c_f/\alpha,\log(1/\tau_{\min}))}
       \int_{T_-}^{T_+}E_N(e^{-z})dT\,dz\le C
 \tag{G13}
\]
uniformly over ALL finite degrees N in this fixed dimension.
The scalar predictor is included in every polynomial space.

The literal birth source retains a uniform positive full-observation
Bayes loss. Its exact joint kernel conditional on the source x is
\[
 K_\tau^\epsilon(o-x,d)
 =\tau^{-n}E_Z\!\left[
   \rho\!\left(\frac{o-x-\epsilon Z}{\tau}\right)
   \eta_g\!\left(d+\frac{o-x-\epsilon Z}{\tau}\right)\right].
 \tag{G14}
\]
On the fixed birth strip \(T_--b\le\tau\le T_+-a\), restrict |Z|<=1
and compact x,o,d to obtain a uniform positive lower bound.
Both densities are bounded above. The unchanged native per-color
spatial birth masses then imply
\[
 \int_{T_-}^{T_+}\int_{T-b}^{T-a}{\cal S}_{N,T}(\tau)
                         d\tau\,dT\ge c_{\rm birth}>0
 \tag{G15}
\]
for EVERY degree N. This uses the true source, not a conjectural
post-continuation coarse floor.

After multiplying G12 by the integrating factor e^(-C*tau),
C is now independent of degree, the fine budget G13 is independent
of degree, and the source obligation G15 is independent of degree.
The remaining possible closing step is a degree/space approximation
for the ACTUAL transport \({\cal T}_N\), perhaps using the retained
receiving form. It has not been proved. In particular all endpoint
moments do not bound the normalized conditional multiplication norm
in PGRS15, and polynomial closure in a subexponential weighted L2
space cannot be assumed to be invariant under the multiplication
operator's graph closure.

Exact dependencies:
- SPC v1 1e1b06e24fc87de902e1325ee228a517ba72051d and audit
  3a29c1e0905034fa5076f0f29f3d6a774a54cfdd.
- PGRS v1 3c8c348a7e3b15516f1748669c431284c87ee92b, Section 6,
  and audit 082a9fb4e49e19aefd229ac1caafc0d0e1c008e4.
- HBA v1 1a995bcfbe23f20babad874b4c5dd4c7a3b847aa for the exact
  common-time hidden-birth source and positive source face.
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 and GSR
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4 only through SPC19's
  SAME-profile endpoint domination.

Provenance: the author and /root independently identified the cutoff
and favorable-Fatou repair. This note preserves its one-sided scope.
The target Hölder problem is still unresolved.
