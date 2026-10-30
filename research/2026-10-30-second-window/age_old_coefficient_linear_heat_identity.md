# A linear old-coefficient potential retains the small power factor

Date: 2026-10-30. Author: /root/age_entropy.
Status: exact auxiliary identities and finite-direction decomposition.
No covariance-rectangle assembly or zero-base-blur conclusion is claimed.

## OCL1. Scalar old coefficient and one matching heat direction

Let 1<p<2, a=p-1, H=n^p m^(1-p), r=n/m, and B=g_m/m. Suppose n,m,g_m
solve the SAME auxiliary equation partial_s f=D^2 f for one fixed
constant-coefficient directional derivative D. Choose C>=sup B, and set

    Q=a H(C-B)>=0.                                 (OCL1)

This is not claimed to be convex. Its exact Hessian in the heat direction
is particularly useful:

    -partial_s integral Q
      =a integral H[-2p (DB)(D log r)
                           +p a(C-B)|D log r|^2].  (OCL2)

Indeed H B is the perspective of u^p B. Its directional heat Hessian
is H[2p(DB)(D log r)+p a B|D log r|^2], while that of H is
p a H|D log r|^2. Subtracting and multiplying by a proves (OCL2).
Equivalently, the adverse old-coefficient cross term satisfies

    p a integral H (DB)(D log r)
        =(1/2)partial_s integral Q
                    +(p a^2/2)integral H(C-B)|D log r|^2.     (OCL3)

If |B|<=B_*, take C=B_* (or any larger fixed number). Then
0<=Q<=2a B_* H. Its auxiliary endpoint is O(a)H, and the relative
Fisher debit in (OCL3) has size a^2. Thus this identity avoids dividing
an a-sized physical error by an a-sized old-coefficient convexity
constant. It requires the SAME directional heat derivative as the
physical cross term; replacing it by an unrelated scalar heat derivative
would be invalid.

For generator c D^2, divide the auxiliary derivative in (OCL3) by c.
All formulas retain physical, spatial and auxiliary boundary terms in
any application. They can first be made with compact cutoffs and
positive regularization.

## OCL2. A finite rank-one decomposition of a symmetric matrix

Every symmetric d by d matrix B has a finite decomposition

    B=sum_l beta_l theta_l tensor theta_l,          (OCL4)

using fixed directions theta_l=e_i and theta_l=e_i+e_j, i<j. One
explicit choice is

    beta_(ij)=B_ij,
    beta_i=B_ii-sum_(j!=i)B_ij.

The linear coefficients beta_l are bounded whenever B is bounded.
If B=g_m/m, each beta_l is itself the quotient of the corresponding
LINEAR coefficient numerator and m, hence shares every common heat
equation. With D_l=theta_l.grad_v,

    (div_v B).grad_v log r
             =sum_l (D_l beta_l)(D_l log r).        (OCL5)

Therefore each term in the physical old-coefficient divergence is of
the scalar form in OCL3. Introduce independent common covariance
parameters s_l with generator D_l^2 and define
Q_l=a H(C_l-beta_l)>=0. The sum of the old cross terms is then a
DIVERGENCE in the finite vector of covariance parameters, plus an
O(a^2) sum of directional relative-Fisher terms.

This is stronger algebra than an a-sized squared-gradient payment,
but it is not one scalar auxiliary derivative: different s_l correspond
to different positive covariance directions. Any integration must keep
the faces of the actual parameter domain. Bounded coefficients alone
do not permit replacing sum_l partial_(s_l)Q_l by the derivative of
one potential along a diagonal heat path.

## OCL3. Exact three-leg kinetic polarization

For one velocity direction theta, define the kinetic directional
derivative at slope c by

    D_c=theta.grad_v-c theta.grad_x.

Fix three distinct positive slopes c1,c2,c3. Put

    alpha_i=product_(j!=i) c_j/(c_i-c_j).

These are the Lagrange interpolation coefficients for evaluating a
quadratic polynomial at zero, so

    sum_i alpha_i=1,
    sum_i alpha_i c_i=0,
    sum_i alpha_i c_i^2=0.                          (OCL6)

For any smooth f,g this yields the EXACT identity

    (D_0 f)(D_0 g)=sum_i alpha_i(D_(c_i)f)(D_(c_i)g). (OCL7)

Some alpha_i are negative; those signs must be retained. Combining
(OCL5)--(OCL7) expresses the physical old divergence cross term as a
finite signed combination of the matching oblique cross terms. Each
has the linear heat identity OCL3 in its own common covariance direction.

For slopes c_i=b_i h_i with h_i in [eta,2eta] and fixed b_i chosen
so these slope intervals are disjoint, the alpha_i are uniformly
bounded and their h-derivatives are O(1/eta). Thus an actual integration
by parts in h_i also differentiates alpha_i and creates a bounded
O(a/eta)H term. It is not a free constant-coefficient replacement.

For comparison, two distinct oblique directions give only an inequality
for products after a squared-gradient bound, not the exact quadratic
identity (OCL7). That inequality is compatible with PCH's controlled
indefinite potential, but its adverse relative-Fisher term appears on
the main leg as well as the small leg. A small secondary slope alone
does not automatically absorb an arbitrarily large main-leg coefficient.

## OCL4. The covariance-box faces, including their adverse signs

Here is an explicit integration that retains every auxiliary face.
Let s=(s_1,...,s_L) range in Q_eta=[eta,2eta]^L. Suppose the common
Gaussian flow has partial_(s_l)=D_l^2, and write

    I_l(s)=p a integral H_s(D_l beta_l)(D_l log r_s),
    Q_l(s)=integral a H_s(C_l-beta_l).

For bounded differentiable weights w_l(s), OCL3 and integration by
parts give EXACTLY

    average_(Q_eta) sum_l w_l I_l
      =(1/(2 eta^L)) sum_l {
          integral_(s_l=2eta) w_l Q_l dS
         -integral_(s_l=eta) w_l Q_l dS
         -integral_(Q_eta)(partial_(s_l)w_l)Q_l ds }
       +(p a^2/2) average_(Q_eta) sum_l w_l
          integral H_s(C_l-beta_l)|D_l log r_s|^2.  (OCL8)

Assume |beta_l|<=B_l, C_l>=B_l, |w_l|<=K_l and
|partial_(s_l)w_l|<=K'_l/eta. Put Hmass(s)=integral H_s. Convex
perspective data processing gives Hmass(s)<=Hmass(eta,...,eta) on the
whole box. Thus (OCL8) has the rigorous upper bound

    average sum_l w_l I_l
       <=C_box a Hmass(eta,...,eta)/eta
          +(a/2) average sum_l K_l(C_l+B_l) D_l^p,

    D_l^p=p a integral H_s|D_l log r_s|^2,          (OCL9)

where C_box depends only on the finite listed bounds and number of
directions. This displays an O(a) multiple of directional Fisher
dissipation, which can be absorbed if the COMPLETE physical balance
has fixed positive coefficients in those same directions and a is
small enough.

The face term in (OCL9), however, is O(a/eta), not O(a). If a weight
w_l is nonnegative and constant, its lower-face term is favorable and
may be dropped. The exact three-leg formula has a negative middle
coefficient, so its corresponding lower face is adverse. When slopes
also vary, the interior derivative of w_l must be paid as displayed.

For a recent cohort of fixed age h, the cap gives Hmass<=L h^(-a),
uniformly in s. This does not cure the 1/eta in (OCL9). In particular
the age damping p H/h cannot absorb that bound as eta tends to zero
with h fixed. A proof still needs an actual telescoping/corner estimate
or another control of the adverse faces. Calling a covariance box a
single scalar heat rectangle loses exactly this issue.

## OCL5. Exact remaining assembly obligation

PCH13 shows that the physical old coefficient enters with sign
+p(p-1) H grad_v log r . div_v B. Equations OCL3--OCL7 identify a way
to exchange this particular term for finitely many small auxiliary
potential endpoints and a smaller relative-Fisher loss. The finite
matrix decomposition introduces no unbounded mark-evaluation norm.

To use it, however, one still needs a positive kinetic observation with
the required independent covariance parameters, a complete physical/
auxiliary rectangle retaining all its faces and parameter derivatives,
and a quantitative inequality relating those faces to the target
entropy. The original current, source, age damping and observation
commutator must be included in that same construction. No natural-scale
spatial blur is removed by naming this algebra. In particular this
note proves no fixed-source recent-base power bound.
