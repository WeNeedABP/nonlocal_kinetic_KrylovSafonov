# Quantitative joint-height and decision reserve for the gray-corrected loss

Date: 22 November 2026. Author: /root.
Identifier: **QSR35**.
Status: proved finite-dimensional convexity and constant-floor identity;
independent written review requested. No variable-row or covariance-copy
closure is asserted.

## 1. Exact loss and admissible strip

Use the complete JCL35 loss, exact source
c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58, and the ZBF35 common-buffer
identity, exact f406000a830a2ce23c582918ed7f6df7c1128edd.
The question is whether the joint convexity has a quantitative decision
reserve that can be retained before attempting the actual constrained
repair estimate. This note isolates that reserve, without assuming the
repair estimate.

Write z_i=beta h_i, g_i=exp(-z_i), ell=exp(-B), and E=exp(B/2).
Assume z_i>=0, |z_0-z_1|<=B, and |theta|<=B/2. Set

    L_R(z,theta)=g_0 exp(theta)+g_1 exp(-theta)
          -2 sqrt(g_0 g_1)+R(g_0+g_1-1-ell).                 (Q1)

This domain is convex. Both an original capped pair and the common
future-buffer pair of ZBF lie in it, because the common shift does not
change their height difference. Fix R>E and 0<kappa<1. Put

    c_R=1-E/[(1-kappa)(R-E)].                                (Q2)

The useful case is c_R>0; for example kappa=1/2 and R>=5E
give c_R>=1/2. As R tends to infinity at fixed B,kappa,
c_R tends to one.

## 2. An explicit Hessian lower bound

Let u=g_0 exp(theta), v=g_1 exp(-theta), and r=sqrt(g_0g_1).
In the coordinates (z_0,z_1,theta) the height block, mixed column
and decision entry of the exact Hessian are

    A=diag(u+Rg_0,v+Rg_1)-(r/2) 11^T,
    c=(-u,v)^T,  D=u+v.                                     (Q3)

For any xi=(xi_0,xi_1), the ratio strip implies

    (r/2)(xi_0+xi_1)^2
       <=r(xi_0^2+xi_1^2)
       <=E(g_0xi_0^2+g_1xi_1^2).

Consequently A>=diag(u,v)+(R-E)diag(g_0,g_1).
Also u^2/g_0+v^2/g_1<=E(u+v), since both exp(theta) and
exp(-theta) are at most E. Weighted Cauchy--Schwarz and Young
therefore give, for every real zeta,

    2 zeta(-u xi_0+v xi_1)
      >=-(1-kappa)(R-E) sum_i g_i xi_i^2
           -E(u+v) zeta^2/[(1-kappa)(R-E)].

Dropping only the additional nonnegative diag(u,v) block proves

    (xi,zeta)^T Hess(L_R) (xi,zeta)
       >=kappa(R-E) sum_i g_i xi_i^2
                              +c_R(u+v)zeta^2.              (Q4)

Every coefficient here is explicit, and no source/receiver symmetry
is involved. The gray constant has zero Hessian. Q4 is stronger than
a qualitative assertion of joint convexity on this strip.

## 3. Complete finite receiving increments

For two points X=(z,theta), X'=(z',theta') in the same convex strip,
put X_s=X+s(X'-X), 0<=s<=1. Let

    B_i=g_i'-g_i+g_i(z_i'-z_i),
    D_dec=(theta'-theta)^2
             int_0^1 (1-s)[u_s+v_s]ds.

Both quantities are nonnegative; the first is the exact exponential
Bregman remainder. The integral Taylor formula and Q4 prove

    L_R(X')-L_R(X)-grad L_R(X).(X'-X)
       >=kappa(R-E)(B_0+B_1)+c_R D_dec.                     (Q5)

This is a finite receiving inequality, not a small-increment
expansion. In D_dec the height and decision vary on the SAME joint
segment. Replacing u_s+v_s by an unrelated source or receiver
density would require an additional comparison. No such
replacement is used here.

The receiving pair may belong to the opposite active cap, or both
caps may be at their plateau. The entire segment still lies in the
convex strip, so Q5 includes those cases. A common future height
buffer multiplies g_i,u,v,B_i,D_dec by its common positive factor
and leaves the statement valid.

## 4. Exact constant-floor cancellation of the linear decision term

Fix a finite phase prior mu and a positive Gaussian observation
K(y-Az), where A is one common invertible linear coordinate change.
Let

    a_i(y)=int K(y-Az)g_i(z)mu(dz),
    theta(y)=(1/2)log[a_1(y)/a_0(y)].

The height ratio strip makes |theta|<=B/2. At every y,

    int K(y-Az) partial_theta L_R(z(z),theta(y)) mu(dz)
            =exp(theta)a_0-exp(-theta)a_1=0.                 (Q6)

For a physical velocity mark w, let e_w denote its phase translation.
The actual source change is z -> z+e_w and the corresponding output
translation is y -> y+A e_w. After that output change of variables,
the full raw prior first-variation receiving increment is the
integral of

    L_R(z(z+e_w),theta(y+A e_w))-L_R(z(z),theta(y))

against mu(dz)K(y-Az)dy. Here z(z) denotes the vector of two
dimensionless height values; the repeated letter is only a notation
for evaluation, not a new phase coordinate.

Subtract its actual height tangent at the source. Q5 then leaves
the linear term

    partial_theta L_R(z(z),theta(y))
                          [theta(y+A e_w)-theta(y)]

and the two nonnegative reserves in Q5. For a CONSTANT mark
coefficient a, Q6 makes the linear term integrate to zero: the
bracket depends on y,w but not on the source phase.

The same calculation applies to the opposite mark. Pairing and
integrating over any finite stable annulus yields the exact
constant-floor current lower bound with its height Bregman and
joint-segment decision reserves. Under the usual fixed-classical
bounded-derivative hypotheses, the paired core is O(|w|^2) and the
tail is bounded, so the same identity extends to the full stable
mark measure for every 0<sigma<2. Alternatively the finite-annulus
statement alone already has no approximation or missing receiver.

In physical height variables, the subtracted tangent is
sum_i beta partial_(z_i)L_R delta_w^2 h_i. Thus this identity
is a comparison involving the CONSTANT-floor height tangent.
It does not silently replace the actual original material
derivative or its original kernel by that constant floor.

## 5. Precisely what this does not prove

For a phase-dependent row q(z,w), the linear decision term carries
q(z,w) inside Q6 and need not vanish. NDS35,
2e3a9cd61bf3179d56a406677a836794d479fead, also shows why the
selected negative part of the leading decision current cannot be
cancelled by the signed constant-floor identity.

QSR supplies a quantitative reserve available BEFORE that selected
repair or covariance-copy comparison. A closing argument must still
bound the actual constrained repair functional on the SAME prior,
retaining the original material subtraction and the native paid
height history. It must then compare the very same joint-segment
decision reserve with the complete observer-copy derivative.
Neither comparison follows merely from Q4 or Q5.

The result is therefore a reusable finite-mark convexity estimate,
not a relative clock, a new target coefficient class, or a
counterexample. Its explicit R-dependence may help choose an observer
amplitude only AFTER the missing complete comparison is proved.

This text was preserved through the GitHub connector during the
observed execution-environment outage; no local write is claimed.
