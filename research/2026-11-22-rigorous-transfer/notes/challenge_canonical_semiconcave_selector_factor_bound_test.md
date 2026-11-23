# Canonical semiconcave selectors do not inherit a uniform Hilbert factor bound

Date: 22 November 2026 UTC. Author: `/root/proof_challenge`.
Identifier: **CSF35**. Status: auxiliary coefficient-class diagnostic; independent audit requested.

## 1. Exact question and scope

The proposed restricted policy is the smooth canonical Pucci selector of one nonnegative full-phase semiconcave potential U:

    q_U(z,w)=a+(b-a) theta(delta_w^2 U(z)/(epsilon min(|w|^2,1))),
    0<a<b,
    theta(s)=1 for s<=0, theta(s)=0 for s>=1,

where theta is a fixed smooth nonincreasing function. Does a fixed semiconcavity constant, nonnegativity, and a structural pointwise source bound imply a structural Hilbert factor bound for q_U?

The answer is no, already for d=1. The following construction retains those properties, and U is even an exact quadratic inf-envelope of a nonnegative smooth original height with a small source for EVERY allowed row. It does not supply two complementary native heights, a unit sharp modulus, or an actual-law coefficient-information lower bound. A potential- or label-weighted occupation estimate therefore remains a separate possibility.

The precise ancestry is HFA, `research/legacy-root/notes/2026-10-27a/hilbert_factorization_adjoint_entropy_20261027a.md`, **c925537ab77f4b2a0c4c42ca44f89dcf37324e93**, and its Holder closure HHC, **91d0e17d7e2a61655f7f81243d59059d028f830a**. Both were read in full. HFA already gives the Walsh matrix lower bound for arbitrary rows. The new check here is that the SAME matrix is realized by a canonical sign selector of ONE smooth semiconcave nonnegative height, with its actual quadratic-envelope representation and pointwise source retained. No new obstruction to the target theorem is claimed.

## 2. A smooth potential encoding the Walsh rows

Let N=2^m. Write H_N for the N by N Walsh matrix, so its entries are +/-1 and all singular values equal sqrt(N). Choose N centers x_i in (-1/2,1/2), with pairwise disjoint intervals of radius ell/2, where ell=1/(10N). Take smooth cutoffs chi_i with

    0<=chi_i<=1,
    chi_i=1 on |x-x_i|<=ell/4,
    support chi_i contained in |x-x_i|<ell/2,
    |chi_i^(k)|<=C_k ell^(-k).

Fix L>=16 and put r_j=ell L^(-j), 1<=j<=N. Let rho be a fixed nonnegative smooth even function, supported in 1<|u|<2 and equal to one on 5/4<=|u|<=7/4. The annular supports of rho(v/r_j) are disjoint. Define

    psi_i(v)=sum_(j=1)^N (H_N)_(i,j) r_j^2 rho(v/r_j),
    V_N(x,v)=A r_1^2+d_0 sum_(i=1)^N chi_i(x) psi_i(v).       (C1)

Here d_0>0 is a fixed sufficiently small constant, and A=2d_0 max(1,||rho||_infinity). All sums are finite. At any (x,v), at most one spatial cutoff and one radial bump are nonzero. Consequently

    d_0 r_1^2<=V_N<=C d_0 r_1^2,
    |D_v V_N|<=C d_0 r_1,
    |D_x V_N|<=C d_0 r_1^2/ell,
    ||D_(x,v)^2 V_N||_op<=C d_0.                    (C2)

The lower bound follows directly from A's choice; increasing A by a fixed factor if necessary also covers the arbitrary fixed bump norm. The Hessian estimates use r_1/ell=L^(-1). Choose d_0 once so the last bound is at most one. V_N is constant outside the compact set where the product cutoffs are supported; its constant value is A r_1^2.

For an optional exact zero birth, take a fixed smooth eta:[0,1]->[0,1], eta(0)=0, eta=1 on [1/2,1], and bounded eta'. Set

    U_N(t,x,v)=eta(t)V_N(x,v).                       (C3)

Then U_N>=0, U_N(0,.)=0, and the full-phase upper Hessian bound is at most one at every time. No classical derivative bound grows with N except derivatives of order three and higher.

For t>=1/2, x in the plateau of chi_i, v=0, and 5r_j/4<=|w|<=7r_j/4,

    delta_w^2 U_N=2d_0(H_N)_(i,j)r_j^2.              (C4)

Fix epsilon=d_0/4, independently of N. All these marks have |w|<1. If (H_N)_(i,j)=1, the argument of theta in C4 is at least 32d_0/(49epsilon)>1, and if it equals -1 the argument is negative. Hence

    q_(U_N)=a when (H_N)_(i,j)=1,
    q_(U_N)=b when (H_N)_(i,j)=-1.                  (C5)

This is not a pointwise-representative construction. Restrict marks further, for example to 7r_j/5<|w|<8r_j/5, and sources to |v|<r_N/20. Both receivers remain inside the relevant constant bump plateau, the sender lies outside every bump, and no other radial bump contributes. Thus C4--C5 hold on open source/mark rectangles of positive measure. The smooth source dependence and the evenness in w are literal.

## 3. Complete pointwise sources are uniformly small

Write nu(dw)=|w|^(-1-sigma)dw and

    J_U=(1/2) int |delta_w^2 U| nu(dw),     0<sigma<2.

The global Hessian and amplitude bounds give

    |delta_w^2 U_N|<=C d_0 min(|w|^2,r_1^2),
    J_(U_N)<=C_sigma d_0 r_1^(2-sigma).             (C6)

These retain the entire real receiving line, including its large tail. The material derivative obeys

    |Y U_N|<=C d_0[r_1^2+r_1^3/ell],              (C7)

because a nonzero x derivative requires |v|<=2r_1. Therefore, for EVERY increment-even comparison row k in [a,b],

    |(Y+L_k)U_N|<=C_(a,b,sigma) r_1^(2-sigma).      (C8)

The source tends to zero with N. This is stronger than a one-sided structural source bound and is not merely an estimate on selected contacts or on an auxiliary carrier.

## 4. U is an exact quadratic inf-envelope of a nonnegative original height

Fix Q=4. At each time define

    Gamma_t(z)=Q|z|^2/2-U_N(t,z),   z=(x,v),
    F_N(t,y)=Gamma_t^*(Qy)-Q|y|^2/2.               (C9)

The Hessian bound in C2 gives D^2 Gamma_t>=3 Id. Gamma_t is smooth and strongly convex, with a quadratic exterior. Its Legendre transform is therefore smooth. Since U_N>=0, Gamma_t(z)<=Q|z|^2/2, so its conjugate is at least |p|^2/(2Q). Thus F_N>=0 globally. Convex duality gives the exact representation

    U_N(t,z)=inf_y [F_N(t,y)+Q|z-y|^2/2].           (C10)

The minimizing map is the global smooth bijection

    y=z-Q^(-1) grad_z U_N(t,z),
    F_N(t,y)=U_N(t,z)-|grad_z U_N(t,z)|^2/(2Q).     (C11)

In particular 0<=F_N<=C r_1^2. The inverse map has uniformly bounded derivative. Differentiating C11 yields

    grad_y F_N=grad_z U_N,
    D_y^2 F_N=D_z^2 U_N [Id-Q^(-1)D_z^2 U_N]^(-1),
    partial_t F_N(t,y)=partial_t U_N(t,z).          (C12)

The material derivative changes by only
`(v_y-v_z) partial_x U_N`, bounded by C r_1^3/ell. Together with the amplitude and Hessian bounds, this proves

    F_N(0,.)=0,
    sup_(t,y)|Y F_N|+sup_(t,y)J_(F_N)
                                      <=C r_1^(2-sigma).         (C13)

Every full receiving tail is included. In particular the original F_N also has a uniformly small pointwise source for every row in [a,b]. This envelope is not being justified by a merely formal semiconcavity analogy.

## 5. The unavoidable factor complexity

Suppose q_(U_N)(z,w)=<B(z),C(w)> in a real Hilbert space, with ||B||<=B_* and ||C||<=C_*. A time-dependent mark factor is also allowed; fix almost any t in [1/2,1]. The open rectangles from section 2 yield the matrix

    A_N=a_0 J_N-e_0 H_N,
    a_0=(a+b)/2,       e_0=(b-a)/2.                (C14)

Here J_N has every entry one. By the Hilbert--Schmidt/nuclear norm inequality used in HFA,

    ||A_N||_*<=N B_* C_*,
    ||A_N||_*>=e_0 N sqrt(N)-a_0 N.

Consequently

    B_* C_*>=e_0 sqrt(N)-a_0.                      (C15)

This applies to any Hilbert dimension and to almost-everywhere factor representations: Fubini on the finitely many positive-measure rectangles supplies compatible representatives. The lower bound concerns the exact multiplier of the smooth canonical selector, not an arbitrary row substituted afterward.

## 6. Surviving question

Fixed full-phase semiconcavity, nonnegative height, a genuine quadratic inf-envelope, zero birth, and even a small complete pointwise source do not supply the uniform coefficient-factor hypothesis of HFA/HHC. A proof cannot infer that hypothesis simply because the row is chosen by the sign of the paired increment of one potential.

The construction does not provide the complementary native pair or its unit sharp modulus. It also does not estimate the coefficient-information functional along the actual canonical controlled law. In particular it does not refute an estimate weighted by the original height, its receiving action, or a genuine common native label. The next meaningful positive test is exactly such a weighted actual-law inequality; unweighted factor complexity has now been isolated and cannot serve as its proxy.
