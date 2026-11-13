# Polynomial regression: exact Student score, degree gains, and the full physical current

Date: 2026-11-13 UTC. Authors: /root (score and polynomial proposals),
with complete derivations by /root/native_communication.
Abbreviation: **PGRS**, version 1.
Status: auxiliary exact identities and conditional closing interface;
independent audit requested. No uniform degree estimate is claimed.

AFRP cancels the first scalar transport term by affine regression.
This note proves the fixed-degree physical estimate suggested by /root
and the exact Student-score identity. The latter replaces the apparently
arbitrary spatial derivative by a conditional polynomial projection.
The remaining issue is now a precise multiplication operator and the
degree dependence of the physical bound.

## 1. Same parent, fixed spatial error, and polynomial predictors

Keep AFRP's SAME actual ordinary natural population, original observed
birth S, immutable I, full physical row Q=q g_+/g, and independent
Y~eta, Z~N(0,Id). For c=L-tau set
\[
 O=X_c+\tau Y+\epsilon Z,\qquad D=V_c-Y,\qquad
 0<\epsilon\le\tau_{\min}\le\tau.
 \tag{PGRS1}
\]
The Gaussian error is fixed along the characteristic. It has no
tau-generator. The Student eta has bounded logarithmic gradient:
\[
 |\nabla\log\eta(y)|\le C_\eta .
 \tag{PGRS2}
\]

Let P_N be the real polynomials in D of total degree at most N.
At each (S,O), project I onto this finite-dimensional conditional
polynomial space. Write
\[
 g_N(S,O,D),\quad R_N=I-g_N,\quad
 e_N(S,O)=E[R_N^2\mid S,O],\quad {\cal E}_N=E R_N^2.
 \tag{PGRS3}
\]
The conditional joint density is strictly positive because epsilon>0,
as in AFRP. Every conditional polynomial Gram matrix is therefore
positive definite. Its entries are finite whenever the required
moments are finite. Coefficients are smooth in O and locally absolutely
continuous in tau at a fixed natural classical stage.

For the physical polynomial estimate alone, 2N<n+2sigma is enough.
A finite-space kinetic differentiation requires a moment of degree
2N+1. The next-degree gain uses degree 2N+2. A convenient sufficient
choice for the full conditional global formulas, including the
integrability discussion in Section 6, is
\[
 n+2\sigma>4N+2 .
 \tag{PGRS4}
\]
NML permits such a FIXED lift for every prescribed fixed N.
No degree-dependent dimension diagonal along alpha is asserted.

All conditional expectations retain the real incoming phase (t,X,V).
No conditional coefficient is frozen or substituted for the physical row.

## 2. A fixed-degree pointwise physical estimate

For every polynomial P of degree at most N,
\[
 \boxed{\qquad
 |L_QP(v)|^2\le C_N\,\Gamma_QP(v),\qquad
 \Gamma_QP=\int|P(v+w)-P(v)|^2Q(v,w)\nu(dw).
 \qquad}
 \tag{PGRS5}
\]
The constant depends on the fixed degree and dimension but not on
the polynomial, source point, or derivatives of q.

Here is the complete reason. On |w|<=1 expand
\[
 P(v+w)-P(v)=\sum_{1\le|\beta|\le N}
                      c_\beta(v)w^\beta .
\]
The positive finite Gram form
\[
 \int_{|w|\le1}\left|\sum c_\beta w^\beta\right|^2\nu(dw)
\]
controls sum |c_beta|^2 uniformly on this finite-dimensional
coefficient space. Its null space is zero: a polynomial vanishing
almost everywhere on a ball is identically zero. The actual small
row has a uniform lower comparison with nu, so the same control
holds by Gamma_(Q,small).

In the canonical compensated generator the small action is a
bounded linear combination of these Taylor coefficients. The
first-order coefficients multiply the uniformly bounded canonical
small drift; every coefficient of order at least two multiplies
an absolutely integrable small-mark moment. Uniform small-row
upper bounds prove that those multipliers are bounded.
Thus |L_(Q,small)P|^2<=C_N Gamma_(Q,small)P.

The full large-mark rate is bounded uniformly for the Student
natural row. Cauchy--Schwarz gives
|L_(Q,large)P|^2<=C Gamma_(Q,large)P.
The full large integral is finite if 2N<n+2sigma, by NDP4.
Combining both pieces proves PGRS5. The possible growth of C_N
is retained; no bound uniform in N is implicit.

## 3. The exact derivative identity, including the fixed Gaussian

For a fixed parent phase (x,v), the joint kernel in (o,d) is
\[
 K(o,d\mid x,v)
   =\eta(v-d)\varphi_\epsilon(o-x-\tau(v-d)).
\]
A direct derivative gives
\[
 \left(\partial_{o_i}-\tau^{-1}\partial_{d_i}\right)K
 =\tau^{-1}(\partial_i\eta)(v-d)
                 \varphi_\epsilon(o-x-\tau(v-d)).
 \tag{PGRS6}
\]
The two derivatives of the Gaussian cancel exactly.
Thus this identity is valid for every positive fixed epsilon,
not only for a formal zero-Gaussian observation.

Define the ACTUAL score random variable
\[
 S_i^\eta=\tau^{-1}\partial_i\log\eta(Y),\qquad
 |S^\eta|\le C_\eta/\tau .
 \tag{PGRS7}
\]
When I occurs in an integrand, its correlation with this actual
score must be retained. Replacing it by an unrelated averaged
score would be wrong.

Differentiate the conditional normal equation
E[R_N p(D)|S,O]=0 for p in P_N, multiplying first by the
unconditioned output density. Use PGRS6 and integrate the
d derivative by parts. The derivative of p gives
E[R_N partial_(d_i)p]=0 by lower-degree orthogonality.
The result is
\[
 E[(\partial_{o_i}g_N-\tau^{-1}\partial_{d_i}g_N)p(D)
                                               \mid S,O]
 =E[R_N p(D)S_i^\eta\mid S,O].
\]
Both derivative terms on the left are polynomials of degree at
most N. Therefore, with Pi_N denoting the conditional L2
projection onto P_N,
\[
 \boxed{\quad
 \partial_{o_i}g_N-\tau^{-1}\partial_{d_i}g_N
                  =h_{N,i}:=\Pi_N(R_NS_i^\eta).
 \quad}
 \tag{PGRS8}
\]
In particular
\[
 \sum_i E[h_{N,i}^2\mid S,O]
                  \le {C_\eta^2\over\tau^2}e_N(S,O).
 \tag{PGRS9}
\]
This is a genuine bounded-score estimate. It does not assume
a uniform inverse for the conditional moment matrix.

## 4. Current, centered multiplication, and the degree gain

The same envelope calculation as AFRP gives
\[
 {\cal E}_N'
 =2E[R_N D\cdot\nabla_o g_N]
       +2E[R_N L_Q^V g_N]-E\Gamma_Q^Vg_N.
 \tag{PGRS10}
\]
Here L_Q^V and Gamma_Q^V act on the actual parent V, keeping
S,O,Y fixed, so the test polynomial is v->g_N(S,O,v-Y).

Since D.dot.grad_D g_N has degree at most N, PGRS8 gives
\[
 \boxed{\quad
 {\cal T}_N:=2E[R_ND\cdot\nabla_o g_N]
             =2E[R_ND\cdot h_N].
 \quad}
 \tag{PGRS11}
\]
Moreover E[R_Nh_N|S,O]=0. Thus D may be replaced by its
conditional centered value D-bar D in PGRS11.

The fixed-degree physical estimate and Young's inequality give
\[
 \boxed{\quad
 {\cal E}_N'\le C_N{\cal E}_N+{\cal T}_N
                              -\tfrac12 E\Gamma_Q^V g_N.
 \quad}
 \tag{PGRS12}
\]
Every large physical receiver remains in this negative square.

Let
\[
 \Delta_N(S,O)=e_N(S,O)-e_{N+1}(S,O)
             =E[|g_{N+1}-g_N|^2\mid S,O]\ge0.
 \tag{PGRS13}
\]
The polynomial (D-bar D).dot.h_N has degree at most N+1.
Therefore
\[
 {\cal T}_N
 =2E[(g_{N+1}-g_N)(D-\bar D)\cdot h_N].
 \tag{PGRS14}
\]
The exact conditional multiplication norm is
\[
 {\mathfrak M}_N(S,O)
 :=\sup_{0\ne p\in{\cal P}_N}
 \frac{E[|D-\bar D|^2p(D)^2\mid S,O]}
      {E[p(D)^2\mid S,O]}.
 \tag{PGRS15}
\]
It is finite at each ordinary conditional point with the
required moments, but need not have a structural pointwise
bound. Cauchy--Schwarz gives the precise estimate
\[
 \boxed{\quad
 |{\cal T}_N|
 \le {C\over\tau}
      \int P(S,o)
          \sqrt{{\mathfrak M}_N(S,o)e_N(S,o)\Delta_N(S,o)}
                   \,do\,dS .
 \quad}
 \tag{PGRS16}
\]
Only a centered multiplication operator remains in this
bound; there is no uncontrolled spatial derivative written
on its right. Its uniform or appropriately weighted payment
is a new, explicit OPEN obligation.

## 5. Degree-uniform value faces and what a degree average would require

For every N, arbitrary functions of (S,O) alone are allowed,
so
\[
 0\le{\cal E}_N\le{\cal E}_0=B_{\rm prod}^{\epsilon}.
 \tag{PGRS17}
\]
The fine logarithmic budget AFRP12 therefore holds uniformly
over the polynomial degrees admitted in one fixed dimension.

There is also a coarse floor UNIFORM OVER ALL PREDICTORS,
not merely affine ones. At the initial actual product birth,
V and Y are independent with density eta. The joint output
kernel, conditional on the initial x, is
\[
 K_L^\epsilon(o-x,d)
 =L^{-n}E_Z\!\left[
   \eta\left({o-x-\epsilon Z\over L}\right)
   \eta\left(d+{o-x-\epsilon Z\over L}\right)\right].
 \tag{PGRS18}
\]
On fixed compact sets of x,o,d, with L in [L0,2L0] and
epsilon<=1, this has a structural positive lower bound,
obtained by restricting |Z|<=1. The same kernel is bounded
above there. The genuine initial two-color masses therefore
give
\[
 \int_{L_0}^{2L_0}
       E\,\operatorname{Var}(I\mid S,O,D)\big|_{\tau=L}\,dL
 \ge c_0>0 .
 \tag{PGRS19}
\]
Every polynomial risk is at least this full conditional risk.
The floor is uniform in degree within the fixed dimension.

For clarity, suppose CONDITIONALLY that
mathfrak M_N<=M_* for 0<=N<K. Set
F_K=K^{-1}sum_(N=0)^(K-1) E_N.
The pointwise telescoping sum
sum Delta_N=e_0-e_K<=e_0 then yields
\[
 {1\over K}\sum_{N<K}|{\cal T}_N|
 \le {C\sqrt{M_*}\over\tau\sqrt K}
                              \sqrt{F_K{\cal E}_0}.
 \tag{PGRS20}
\]
Cauchy--Schwarz after integration in L and z=-log tau, using
both fine logarithmic budgets, would bound the unweighted
integrated transport by C sqrt(M_*/K).

Two missing steps prevent this from being a closing theorem.
First, PGRS15 has not been bounded uniformly on the actual
conditional laws. Unconditional moments, even many of them,
do not identify that normalized conditional norm.
Second, the physical term in PGRS12 has C_N. A comparison
using max_(N<K)C_N can introduce
exp[L max C_N], which may erase a K^(-1/2) gain.
Neither a uniform C_N nor a cancellation of this factor has
been proved. The retained full negative Gamma term is
available for an argument that actually controls both costs.

## 6. Global legality at each fixed degree

The score identity itself can always be proved first on a
compact output set, where the moment Gram inverse is bounded,
and then read as a local identity. Here is a sufficient
integrability argument for the global formulas at a fixed N.

Conditional on (S,O,X,V), Y has density proportional to
\[
 \eta(y)\exp[-|y-b|^2/(2r^2)],\quad
 b=(O-X)/\tau,\quad r=\epsilon/\tau\le1.
\]
After y=b+rz, bounded grad log eta compares its weight
with a standard Gaussian multiplied by exp(plus or minus C|z|).
All fixed-degree polynomial norms and derivative norms for
these two Gaussian weights are equivalent finite-dimensional
norms. Their constants are independent of b and r.
Consequently, for every polynomial P of degree at most N,
\[
 E[|\partial_D^\beta P(D)|^2\mid S,O]
 \le C_N r^{-2|\beta|}
                           E[|P(D)|^2\mid S,O].
 \tag{PGRS21}
\]
The same inequality survives the conditional mixture over
the actual (X,V).

Taylor expansion of P and its derivatives at zero, followed
by conditional Cauchy--Schwarz and PGRS21, bounds its squared
coefficient norm by
\[
 C_N r^{-2N}\{1+E[|D|^{2N}\mid S,O]\}
                             E[|P(D)|^2\mid S,O].
 \tag{PGRS22}
\]
For g_N, the last factor is at most E[I^2|S,O]<=1.
For h_(N,i), use PGRS9 instead. It follows, for example, that
E[|D|^2|h_N|^2] is bounded on a fixed positive floor by a
constant times 1+E|D|^(4N+2). Jensen and Cauchy--Schwarz
are applied to the conditional moment factors before
integrating over the same output law.

The polynomial full jump moment bound NDP4 similarly controls
E Gamma_Q^V g_N by moments of total degree at most 4N in
(V,Y), with fixed r-floor factors. The physical mean follows
from PGRS5. The transport boundary term for an expanding
spatial cutoff is bounded by E[|R_N|^2|D|], which is finite
under the same moment condition. Thus the compact-output
identity has no residual spatial boundary term.

These estimates justify integration by parts in D, removal
of polynomial velocity cutoffs, and the global chain rule
for the conditional quadratic minimum, on each fixed
positive-tau interval with PGRS4. One may first differentiate
the smooth local moment-matrix formula and then remove the
cutoffs using these bounds. No constants uniform as epsilon
or the floor tends to zero are asserted by this legality
argument; the useful structural estimate is the separate
score bound PGRS9.

## Exact dependencies and provenance

- AFRP f31a2356620d6f3e968296b109cfd0504fb1183f,
  native_affine_regression_potential_and_common_flux_cancellation.md;
  independent scoped audit
  ef6b3b051c02868c3549f9d5d43ebafac80e0655.
- NDP 58b6c550cdbce48c05f300f89e9c978ccefb2af8,
  full_natural_dissipation_pressure_and_pair_curvature.md.
- NML v2 4e3c82f3e99140dcb5623cce6f500514d923e758,
  audit 860cc0e6c2ec920fe27f9508092543a28ddb3759.
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- LFB c70dd6a3dca90da8b3718f11048982872a779bbe.

Parent /root proposed PGRS5, the Student-score differentiation,
and degree averaging. The author verified that the score
cancellation survives the fixed Gaussian, proved the explicit
conditional multiplication bound and the fixed-degree
integrability route, and retained every physical/source face.
The full joint coarse kernel was also independently supplied
by /root/current_bound in the AFRP audit.

The exact original Hölder problem remains unresolved.
