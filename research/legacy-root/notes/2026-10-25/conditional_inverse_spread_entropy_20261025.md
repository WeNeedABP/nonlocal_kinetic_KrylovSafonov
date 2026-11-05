# Convex conditional inverse-spread entropies

Date: 2026-10-25. Author: `/root/uniform_switching`; density-power extension
and its coercivity split supplied by `/root`. Status: complete auxiliary
candidate, author checked; review requested. Physical transport and the
zero-smoothing trace remain open.

## CIE1. Positive Gaussian mixture and convexity

Fix the structural N and beta in (0,1) from MFS. For a positive finite
velocity measure f, let m=f(R^d)>0 and pi=f/m. For N independent samples
V_i from pi, write R^2=sum_i|V_i-Vbar|^2 and R_epsilon^2=epsilon^2+R^2.
For 1<=q<=N define

    Phi_(q,epsilon)(f)=m^q E_(pi^N) R_epsilon^(-beta).

This is convex in f, for every fixed epsilon>0. Here is a direct proof,
which does not assume independence of the actual evolution's coefficients.
The samples only express the polynomial functional of a single measure.

For t>0, completing the square gives

    exp(-t R^2)
      =(Nt/pi)^(d/2) int_[R^d]
                         product_i exp(-t|V_i-b|^2)db.

The Laplace representation of the inverse power therefore gives

    Phi_(q,epsilon)(f)
      =C_(N,d,beta) int_0^infinity
           t^((beta+d)/2-1) exp(-t epsilon^2)
           int_[R^d] m^(q-N) Q_(t,b)^N db dt,
    Q_(t,b)=int exp(-t|v-b|^2)df(v).                 (CIE1.1)

Every weight is positive. Both m and Q are linear in f. The function
F(m,Q)=m^(q-N)Q^N is jointly convex on positive m,Q for 1<=q<=N.
Its diagonal second derivatives are nonnegative, and its Hessian determinant
is

    N(N-q)(q-1)m^(2(q-N)-2)Q^(2N-2)>=0.             (CIE1.2)

This also covers the degenerate endpoints q=1 and q=N. Integrating proves
the claim. Moreover 0<=Phi<=epsilon^(-beta)m^q, so it extends continuously
to the zero measure. For q=1 this is a positive mixture of ordinary convex
perspectives m(Q/m)^N. This mechanism differs from the nonconvex
shrinking-radius functional in ARE.

## CIE2. Exact favorable Gaussian and collision derivatives

Let f_a(x,dv) be a spatial Gaussian convolution. For every fixed t,b in
CIE1.1, m and Q obey the same linear heat equation in (a,x). Hence

    (partial_a-(1/2)partial_xx)F(m,Q)
       =-(1/2)(m_x,Q_x) D^2F(m,Q)(m_x,Q_x)^T<=0.   (CIE2.1)

The positive mixture gives the same nonpositive heat defect for Phi.
This is an exact local identity, or its nonnegative integrated-mixture
version. Global spatial integration requires the usual finite entropy and
justified boundary-flux removal; it is not automatic from total mass alone
when q>1.

At a fixed x, velocity collisions preserve m. Differentiating the N-fold
functional and applying MFS1.1 to its coordinate generators gives

    (partial_t Phi_(q,epsilon))_collision
       <=-c lambda N m^q E_(pi^N) R_epsilon^(-beta-sigma). (CIE2.2)

The full even stable bounds are required for this displayed global
collision inequality. The coefficient in each coordinate may depend on
its actual source velocity and x; source-conditioned spatial convolution
preserves those bounds. No derivatives of the coefficients appear.
For retained-jump or killed laws, the corresponding MFS local restriction
and actual additional terms must be derived before using CIE2.2; they are
not suppressed by this notation.

For q=1, conditional Jensen gives the stronger local form

    m E R_epsilon^(-beta-sigma)
       >=m [E R_epsilon^(-beta)]^(1+sigma/beta).     (CIE2.3)

Thus the functional supplies both a convex Gaussian Fisher term and a
genuine inverse-spread collision dissipation. Neither sign includes the
physical transport contribution.

## CIE3. Density coercivity under a separate pressure budget

Assume the local posterior has finite variance S=E|V-EV|^2. Then
E_(pi^N)R^2=(N-1)S. Jensen's inequality implies

    E R_epsilon^(-beta-sigma)
        >=[epsilon^2+(N-1)S]^(-(beta+sigma)/2).      (CIE3.1)

Fix 0<epsilon<=1 and 1<q<=min(N,2). On S<=1 the right side is at least
the positive structural constant N^(-(beta+sigma)/2). On S>1 and m>=1,
m^q<=m^2S. On m<1, m^q<=m. Consequently, purely algebraically,

    int m^q dx
       <=C_N int m^q E R_epsilon^(-beta-sigma)dx
                    +int m^2S dx+int m dx.         (CIE3.2)

Whenever an actual reference law has a proved quadratic pressure budget,
the last two terms are thus paid quantities. This is a conditional
coercivity split, not a claim that every full stable law has the required
global second moment or pressure estimate in every order.

The entropy endpoint itself can grow like epsilon^(-beta)int m^q. Its
physical transport contains a nontrivial covariance flux, and the auxiliary
heat parameter has an unproved zero-smoothing trace. The simultaneous
favorable collision and Gaussian signs therefore do not by themselves
prove a uniform density power. No AT bound or target conclusion is claimed.
