# A nonlinear receiver variance and its actual amplified source weight

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **NRV37**.
Status: exact conditional decomposition and same-prior mass bounds.
No nonlinear Fisher/copy coercivity or native closure is asserted.

## 1. Exact joint loss and scope

Read PJB37 `9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1`, audited
at `8065e3180dd401802d07fc6f751b1baa73341a6e`, and RFL37 v2
`2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`, audited at
`499dd302c3f638b0bd07a35ee587777856ead0ec`. Use their actual
unweighted prior and decision

    P=Kmu, a_i=K(u_i^k mu), R_i=a_i/P+e,
    c=kp>=1, alpha=(k-1)p/(1-p),
    v_i=R_i^((1-p)/(k-1)),
    ell_e(u,v)=p u^k v^(1-k)+h_e(v)-e^p,
    h_e(v)=p e v^(1-k)+(1-p)v^alpha.                      (N1)

The following sourcewise algebra is valid for any positive old and
receiving decisions v(y), v'(y), at a fixed source z and one mark.
It does not need those two decisions to solve a new auxiliary
optimization. In the physical current v'=v(y+Lw); in the actual
finite copy it is the NEW optimal decision v_s(y+h). Those two
uses must remain distinct.

## 2. Exact conditional perspective variance

Fix u=u_i(z)>0. Define the literal old tilted Gaussian

    B(z)=int K(y-z)v(y)^(1-k)dy,
    dnu_z(y)=K(y-z)v(y)^(1-k)dy/B(z),
    R(y)=v'(y)/v(y),
    m=[E_(nu_z) R^(1-k)]^(-1/(k-1)).                       (N2)

For the actual receiving ratio s=u'/u, PJB's perspective Bregman
has the EXACT conditional value

    int K p v' B_k(u'/v',u/v)dy
      =p u^k B {m^(1-k)s^k-k s+(k-1)E_nu R}
      =p u^k B {(k-1)(E_nu R-m)+m^(1-k)B_k(s,m)}.         (N3)

Both terms on the last line are nonnegative. The first uses the
arithmetic/negative-power-mean inequality. The second is the
ordinary convex k-power Bregman. In particular the unconstrained
minimizer is s=m. With the TRUE receiver cap u'<=1 the minimizer
is s=min(m,1/u), and its additional B_k term is still present.
At any actual receiver its excess over that minimum is favorable.

To verify N3 directly, the perspective Bregman expands as
p[u'^k v'^(1-k)-k u^(k-1)u'v^(1-k)
                         +(k-1)u^k v'v^(-k)].
After division by B the three factors are E R^(1-k), one, and
E R, respectively. This proves the identity without a quadratic
approximation or an output-dependent receiving height.

The full physical constant-row Bregman ALSO retains
int K D_(h_e)(v',v), which is nonnegative. The original paired
delta J source and any upper-cap improvement are additional
resources. N3 does not authorize dropping them from a proposed
complete current comparison.

## 3. Frozen-height decision copy separates a mean defect

For a covariance copy the physical field stays fixed, so s=1.
Define F_k(m)=m^(1-k)+(k-1)m-k>=0. Then N3 becomes

    int K p v' B_k(u/v',u/v)dy
       =p u^k B[(k-1)(E_nu R-m)+F_k(m)].                   (N4)

Thus the physical receiver minimum pays the conditional
fluctuation term, whereas the fixed-height decision increment
also charges the mean defect F_k(m). Its h_e Bregman remains
in both expressions. PJB's finite-copy identity integrates N4
with the NEW optimal receiving decision, so its complete
adaptation is already included.

This is a nonlinear counterpart of a mean/variance decomposition,
but nu_z is an Euler-TILTED Gaussian. It is not the unweighted
Gaussian fiber in GFI37. Neither the fluctuation term nor F_k(m)
has yet been bounded by that theorem with the required weights.

## 4. The amplified source factor is uniformly integrable

When N3 is expanded back into its Gaussian means, its negative
mean term contains the factor u_i^k B_i^(k/(k-1)), where

    B_i=K^*(R_i^(p-1)).

It need not be bounded pointwise, nor be the density of the
original actual law. There is nevertheless a direct SAME-prior
integral bound. Put

    q=k/(k-1), d=(1-p)k/(k-1),
    Delta=1-d=(kp-1)/(k-1)>=0.                            (N5)

Jensen with q>1 gives B_i^q<=K^*(R_i^(-d)). Fubini with the
actual source u_i^k mu then yields

    int u_i^k B_i^q dmu
       <=int a_i R_i^(-d)
       <=int P R_i^Delta <=(1+e)^Delta M.                 (N6)

The last step uses a_i/P<=1 and 0<=e<=1. This is uniform in
p and the rare colored mass. When kp=1, Delta=0 and the right
side is exactly M. A zero colored slot is omitted or obtained
by positive approximation.

For c=kp>1, Delta/p=(c-1)/(c-p)=:s<1. The elementary scalar
bound x^s-x<=1-s for 0<=x<=1, with nonpositive difference for
x>=1, improves N6 to

    int u_i^k B_i^q dmu
       <=int P R_i^p +[(1-p)/(c-p)]M.                     (N7)

This is an additive O(M/c) comparison with the actual
UNSUBTRACTED entropy slot. It is not a relative comparison.
A prefactor of order c would undo that smallness.

There is also a useful exact low-feature localization. For
0<theta<=1, use u_i^k<=theta^(kDelta)u_i^(kd) on u_i<=theta.
Conditional Holder gives K(u_i^(kd)mu)<=a_i^d P^(1-d).
The same Jensen/Fubini proof therefore gives

    int_(u_i<=theta) u_i^k B_i^q dmu
                                    <=theta^(kDelta) M.   (N8)

Here kDelta=k(kp-1)/(k-1), comparable to c-1 at small p.
The source cutoff and posterior are unchanged. No tilted
population is evolved or fitted to a different observation.

## 5. The exact decision Fisher metric, and the remaining task

At the actual output optimum, conditional averaging of ell_e,vv
uses E_(pi_y)(u_i^k+e)=R_i and gives

    H(v_i)=p(k-1)^2/(1-p) * v_i^(alpha-2).

Hence the literal covariance Fisher for a Gaussian generator
in direction L is

    V_L=sum_i int P H(v_i)|L^T grad v_i|^2
       =p(1-p)sum_i int P R_i^p |L^T grad log R_i|^2.       (N9)

This identity is conditional on the ORIGINAL output posterior;
it is not an individual-source Hessian identity. For
f_i=R_i^(p/2), it can also be written

    V_L=4(1-p)/p * sum_i int P |L^T grad f_i|^2.            (N10)

N3--N8 identify the real conditional fluctuation, mean defect,
and an honest amplified source bound. They do not yet compare
the whole physical joint Bregman to N9, and a plain Gaussian
fiber variance cannot simply be identified with that weighted
gradient integral. The cap/source completion, rough residual
row, and exact actual decision remain in the open comparison.
The formulas are intended to support that nonlinear step without
a silent change of posterior or a rare-output constant.
