# True-product diagonal score and the complete ballistic posterior current

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **PDS**, version 1.
Status: proved auxiliary native-source interface; independent audit requested.
No evolved-law score estimate, ordinary-parent flux bound, or target
resolution is asserted.

This extends the RPI product-posterior mechanism to the joint ballistic
observation used in JBP/BTR. At a literal product velocity source, its
unrestricted binary posterior has bounded relative derivatives along
the PHYSICAL jump direction, independently of tau and of an arbitrarily
small output Gaussian width. Consequently the complete physical
current has a bounded clock and retains both small and full large
receiving losses. The source population and its subsequent evolution
must not be identified.

## 1. Actual source and joint observation

Fix 0<tau<=H and epsilon>0. Let the finite colored source measure be
\[
 B_i(dx,dv)=m_i(dx)\eta(v)\,dv,\qquad i=0,1.              \tag{PDS1}
\]
More generally allow a latent parameter a and
\[
 B_i(dx,dv)=\int m_i(dx,da)\eta_a(v)\,dv.                 \tag{PDS2}
\]
The parameter a need not be observed. It can include a parent velocity
center. There is no requirement that m_0 and m_1 agree or have densities.

Assume the probability densities eta_a are positive and C2 with
\[
 |\nabla\eta_a|\le C_\eta\eta_a,\qquad
 |D^2\eta_a|\le C_\eta\eta_a                              \tag{PDS3}
\]
uniformly in a. Fixed Student receivers and their arbitrary translates
satisfy this with one constant. Relative derivatives of
a variable-width receiver scale with its width and are treated below.

Use exactly the joint ballistic coordinates
\[
 F=X+\tau V+\epsilon Z,\qquad D=V-Y,                    \tag{PDS4}
\]
where Y has the fixed positive smooth BTR density rho and Z is a
standard independent Gaussian. Weight the actual source by
\[
 d{\cal N}_B=a_0^{-1}g(V)h(F)\,d(B\otimes\rho\otimes\varphi),
 \quad
 g(v)=e^{-\langle v\rangle^\beta},\
 h(f)=e^{-\langle f\rangle^\beta},\quad 0<\beta<1.       \tag{PDS5}
\]
The irrelevant positive factor a_0 can be omitted. Let u(f,d) be the
posterior of the immutable binary I under this SAME weighted source.

Write
\[
 p_i(f,d)=\int m_i(dx,da)\int
  b_a(v)\rho(v-d)\varphi_\epsilon(f-x-\tau v)\,dv,
 \qquad b_a(v)=\eta_a(v)g(v).                           \tag{PDS6}
\]
The observed colored densities are a_0^{-1}h(f)p_i(f,d), so
u=p_1/(p_0+p_1); the factor h cancels. If one color has zero mass
the statement is trivial. Otherwise both p_i are strictly positive.
The argument also has a weak zero-Gaussian version for tau>0, but no
zero-width passage is needed here.

## 2. Exact physical-direction score

For j=1,...,n put
\[
 {\cal D}_{\tau,j}=\tau\partial_{f_j}+\partial_{d_j}.
\]
The observation kernel k(v)=rho(v-d)phi_epsilon(f-x-tau v)
satisfies
\[
 {\cal D}_{\tau,j}k=-\partial_{v_j}k.
\]
Integration by parts in v therefore gives
\[
 {\cal D}_{\tau,j}p_i
  =\int m_i(dx,da)\int \partial_j b_a(v)\,k(v)\,dv,
\quad
 {\cal D}_{\tau,j}{\cal D}_{\tau,k}p_i
  =\int m_i(dx,da)\int \partial_{jk}b_a(v)\,k(v)\,dv.
                                                               \tag{PDS7}
\]
The first two relative derivatives of b_a are uniformly bounded.
The fixed Gaussian derivatives and rho bounds justify differentiation;
the g factor makes the integrations by parts legitimate. The resulting
bounds contain no inverse power of epsilon or tau:
\[
 |{\cal D}_\tau p_i|+|{\cal D}_\tau^2p_i|\le C p_i.       \tag{PDS8}
\]

There is also the exact posterior score identity
\[
 {\cal D}_\tau u
   =E_{{\cal N}_B}
      [(I-u)\nabla\log b_a(V)\mid F,D].                 \tag{PDS9}
\]
For the latent mixture the conditional expectation includes a.
The factor h(F) is constant on the conditioning fiber and does not
alter this identity.

Writing logit(u)=log p_1-log p_0 and differentiating gives
\[
 |{\cal D}_\tau u|+|{\cal D}_\tau^2u|
       \le C u(1-u).                                  \tag{PDS10}
\]
For example, each conditional color score is bounded, and each
conditional log-density Hessian is bounded by PDS8 and its first
derivative square. This proves PDS10 without assuming a lower bound
on u or on 1-u.

The direction in PDS10 is exactly a physical velocity jump:
\[
 (f,d)\mapsto(f+\tau w,d+w).
\]
It is not either individual derivative partial_f or partial_d.
Integrating the bounded color log scores along |w|<=1 also gives
\[
 u(f+\tau w,d+w)\le C u(f,d),\qquad
 1-u(f+\tau w,d+w)\le C[1-u(f,d)].                       \tag{PDS11}
\]

## 3. Complete original-even physical current

Freeze a genuine hidden source point (x,v,Y,Z), with its actual original
row q(t,x,v,w), which is even in w and satisfies lambda<=q<=Lambda.
No conditional or averaged replacement of this row is made.

Along the physical velocity variable put
\[
 \widehat u(v)=u(x+\tau v+\epsilon Z,v-Y),\qquad
 G(v)=g(v)h(x+\tau v+\epsilon Z),\qquad
 Q(v,w)=q(t,x,v,w){G(v+w)\over G(v)}.
\]
Let r=i-\widehat u(v), i in {0,1}. All constants below are uniform in
the hidden point, tau in (0,H], epsilon>0, the source spatial measures,
and the actual measurable original row.

The relative first and second derivatives of G are bounded. PDS10--11
imply
\[
 |\nabla_v\widehat u(v)|\le C\min(u,1-u),\qquad
 \sup_{|z-v|\le1}|D_v^2\widehat u(z)|
       \le C\min(u(v),1-u(v)).
\]
Pairing the small original marks and retaining the natural small drift
gives
\[
 |L_Q^{sm}\widehat u(v)|\le C\min(u(v),1-u(v))\le C|r|,
 \qquad |G^{-1}L_q^{sm}G|\le C.                        \tag{PDS12}
\]
Indeed the true natural drift is the paired principal value
int_[|w|<=1] w q G(v+w)/G(v) nu(dw), bounded by the relative
first derivative of G and the finite truncated second mark moment.
It is not discarded.

With
\[
 \Gamma_{Q,sm}\widehat u
   =\int_{|w|\le1}Q|\widehat u(v+w)-\widehat u(v)|^2\nu(dw),
\quad
 {\cal R}_{Q,lg}(i,\widehat u)
   =\int_{|w|>1}Q|i-\widehat u(v+w)|^2\nu(dw),
\]
the exact small product rule and the exact full large-rate cancellation
now yield
\[
 \boxed{
 -G(v)^{-1}L_q[G(i-\widehat u)^2](v)
 \le C|i-\widehat u(v)|^2
       -\Gamma_{Q,sm}\widehat u(v)
       -{\cal R}_{Q,lg}(i,\widehat u;v).
 }                                                        \tag{PDS13}
\]
For the small part use
2r L_Q^sm u-Gamma_Q,sm u-(G^{-1}L_q^sm G)r^2.
For the large part use, before integrating,
\[
 -G^{-1}L_q^{lg}[G r^2]
   =-{\cal R}_{Q,lg}
       +r^2\int_{|w|>1}q\nu.
\]
Thus the full natural large receiving rate is never bounded separately
or replaced by a constant.

Integrating PDS13 against the SAME weighted product source gives its
unrestricted-posterior physical current bounded above by C times its
Brier risk, with the indicated negative forms retained. Global legality
is direct: the complete bounded loss times G and its first two velocity
derivatives have the relative bounds just proved; multiplication by G
cancels the receiving denominator in the full large form.

This is a constructive case in which the BTR high-pass defect is paid
by a bounded clock and part of the same negative forms. The argument
uses the product-source score, not polynomial reproduction.

## 4. Fixed small receiver width: the exact scale cost

Suppose instead eta_a is a translate of eta_l with 0<l<=1, where
eta_l(v)=l^{-n}eta(v/l) and the base eta has bounded relative first
and second derivatives. Then
\[
 |{\cal D}_\tau p_i|\le C(1+l^{-1})p_i,\qquad
 |{\cal D}_\tau^2p_i|\le C(1+l^{-2})p_i.
\]
Use the product argument with the physical cutoff |w|<=l. On that
ball the likelihood comparisons have structural constants. Its
second-moment integral times l^{-2} costs C l^{-sigma}. Its retained
natural small drift costs no more than the same scale. For all
|w|>l use the exact receiving/outgoing identity for the original
generator. Hence
\[
 -G^{-1}L_q[G(i-\widehat u)^2]
 \le C(1+l^{-\sigma})r^2
      -\Gamma_{Q,|w|\le l}\widehat u
      -{\cal R}_{Q,|w|>l}(i,\widehat u).                 \tag{PDS14}
\]
The cutoff drift and ground potential at l are retained in the
derivation; original evenness permits the paired cutoff convention.
This statement is uniform over latent velocity centers.

In particular the instantaneous additive source K_l^*mu, written as
a mixture of eta_l(v-v_parent) conditional on the ordinary parent,
has this diagonal-score property for the corresponding receiver eta_l.
At critical l=A tau^(1/sigma), its crude clock is C/(A^sigma tau),
not C/[tau log(1/tau)]. This observation does not replace the stronger
LKB logarithmic kernel barrier or its exact upper boundary term.

## 5. Exact scope and the evolved-law obstruction

PDS1--2 are actual product SOURCE measures. Their ordinary spatial
parent may have a nonzero color-dependent flux. Differentiating that
source as physical time changes introduces the true parent flux and,
in a recent mild law, its complete birth/death and parameter currents.
PDS13 estimates only the physical frozen-row current of its own
product-source posterior. It does not bound the derivative of the
time-dependent product-source risk by itself.

After genuine evolution, the colored phase law generally need not
have a representation PDS2 with uniform relative derivative constants.
Moving the derivatives in PDS7 would then differentiate that actual
velocity law, rather than a known receiver. No such uniform velocity
score has been proved for the measurable original coefficient class.
The exact current of an evolved posterior therefore does not inherit
PDS13 merely because its ancestors were product births.

A legitimate further bridge would have to control this diagonal score
(or its signed current substitute) on the SAME evolved population, or
transfer the COMPLETE product-current ledger while paying the ordinary
parent flux and all source terms. BSC/RMC/COA small-age comparisons are
not, by themselves, a statement that those additional currents vanish.

Dependencies:
- JBP v1 8435117a14ed78899841d99957ccb64c3d01d5e1, same joint observation.
- BTR v1 701e3a868a5ce6d18a5b363f59aeb35094ea7d26, same weighted law
  and complete original physical-current convention.
- SPC v1 1e1b06e24fc87de902e1325ee228a517ba72051d, full large-rate
  cancellation and compensated small product rule.
- RPI v1 (product posterior mechanism), as audited in
  5b190c0400a56147da09be595944cd38c9cefc77; this note proves its
  joint-observation extension directly and does not invoke a new
  source-to-evolved-law passage.
