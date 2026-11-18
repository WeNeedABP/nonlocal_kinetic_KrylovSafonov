# A two-color convex-birth obstruction for pure powered-hinge entropies

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **TCQ28**, version 1.
Status: exact local quadratic criterion and an abstract entropy obstruction. It does not refute a current using the additional OHR outward-curvature drift, a small capped-fold reservoir, or the actual time-strip evolution.

## 1. The complete local quadratic for two weighted populations

Let F(P_0,P_1) be C^2, nonnegative, increasing and concave on the positive quadrant. Assume its derivatives F_i are positive at the point under consideration. Two positive label weights are w_i=u_i^k, k>1. Use constant scalar diffusion coefficient q and suppose only that the live u_i have nonnegative semimartingale drift; setting that drift equal to zero is allowed under these abstract hypotheses.

For clarity, with a scalar phase coordinate, write

    P_i=Gaussian observation of u_i^k mu_i,
    X_i=partial_y P_i,
    xi_i=k partial_v u_i/u_i.

The exact forward weighted-density identity for a zero-drift live u_i is

    partial_t P_i=q partial_yy P_i
         -2q partial_y[Gaussian observation of xi_i u_i^k mu_i]
         +q(1-1/k)[Gaussian observation of xi_i^2 u_i^k mu_i].
                                                               (TCQ1)

The last term is the full favorable convex birth. At zero observation floor the identity is an ordinary pointwise density calculation. At positive Gaussian floor it remains exact with the displayed observed numerators.

Set A=-D^2F>=0 and let Z_i be the observed xi_i u_i^k numerator. Integration by parts in y, followed by conditional Jensen on the favorable birth, yields the local quadratic lower expression

    Q(X,Z)=X^T A X-2Z^T A X+Z^T D Z,
    D=diag[(1-1/k)F_i/P_i].                             (TCQ2)

There is no omitted positive square in this expression: the factor 1-1/k is precisely the retained convexity ratio of u_i^k. Arbitrary positive drifts of u_i add favorable terms because F_i>=0, but are not part of the assumption tested here.

The expression is nonnegative for EVERY X,Z if and only if

    A<=D.                                               (TCQ3)

Indeed `Q=(X-Z)^T A(X-Z)+Z^T(D-A)Z`; necessity follows by choosing X=Z. A strictly retained positive multiple of the frozen Fisher form X^T A X is stronger still and cannot hold if TCQ3 fails.

## 2. Exact equivalence with convexity after the power substitution

Define

    G(u_0,u_1)=F(u_0^k,u_1^k).

A direct Hessian chain rule gives

    D^2G=diag(k u_i^(k-1))
          [D^2F+(1-1/k)diag(F_i/P_i)]
            diag(k u_i^(k-1)).                          (TCQ4)

Thus TCQ3 is exactly convexity of G. This identifies the precise property a complete native-birth square completion would need; changing the outer homogeneity does not remove it.

For comparison, in the SINGLE-coordinate case F(P)=P^p, the quadratic Schur complement is

    p(1-p)(p-1/k)/(1-1/k) times P^p (partial log P)^2.

It is positive when kp>1. That one-coordinate improvement is real, but it does not extend to a two-color overlap that vanishes on both pure axes.

For the geometric two-color entropy `F=(P_0P_1)^(p/2)`, put a_i=p/2 and g_R=sum_i a_i g_i. Optimizing the two independent native logweight gradients leaves

    sum_i a_i g_i^2-g_R^2
        -(1-1/k)^(-1)sum_i a_i(g_i-g_R)^2.

On the relative-color direction g_R=0 this is

    -(k-1)^(-1)sum_i a_i g_i^2<0.                       (TCQ5)

The extra degree-p mass concavity helps the common-density direction, but not this relative-color direction.

## 3. A general zero-axis impossibility

Suppose F extends continuously to the closed positive quadrant and

    F(x,0)=F(0,y)=0,
    F>=0,
    F is not identically zero.                         (TCQ6)

Then G has the same properties. It cannot be convex, because for u,v>0,

    G(u,v)<= [G(2u,0)+G(0,2v)]/2=0                     (TCQ7)

would force G identically zero. Therefore NO such nontrivial C^2 entropy can satisfy TCQ3 everywhere. At some positive point and in some direction the complete quadratic TCQ2 is negative even after the full separate convex births are included.

The conclusion does not use homogeneity. Different finite powers k_i>1 give the same argument after the coordinatewise power substitution. More generally, whenever a proposed increasing label-weight transformation maps zero to zero, joint convexity of the resulting nonnegative overlap on the whole positive quadrant is incompatible with vanishing on both axes.

For a nonsmooth minimum entropy the failure may lie entirely at its switching interface. A positive Hessian on each separate active branch does not resolve that interface: the global finite-difference convexity test TCQ7 still fails. A smoothed version must retain the corresponding unfavorable interface curvature.

## 4. Actual scope and the new outward row

TCQ1--7 test a pure function of the two observed weighted populations, using only their separate nonnegative drifts and their favorable convex births. In a local constant-row calibration, independent endpoint logweight gradients can be assigned on two disjoint latent spatial slices carrying the two colors. This is the same one-time freedom behind the earlier product Schur test. It is not a construction of a full native failure sequence.

In particular the new OHR row supplies more than abstract submartingale drift: on an active tail it provides a positive multiple of the actual RAW paired-curvature A_W. The small capped-fold resource, true receivers, and the common classical equation on a whole future strip may restrict the harmful gradients after time integration. TCQ does not bound or discard those additional terms. It only prevents a claim that choosing k with kp>1, by itself, makes every two-color zero-axis entropy close through its ordinary convex birth.

A valid next step must insert that additional native structure into the COMPLETE signed current or into a corrected functional. A source supremum followed by Gronwall and a claim that the independent convex births leave a uniform Fisher fraction do not follow from TCQ2.

Sources: the finite live-weight identity is derived here and agrees with the sender-held-fixed source convention of GMC28/MSC28. OHR28 v1 is the separately declared new common row at `notes/product_outward_raw_row_and_two_hinge_risk.md`. No target-level conclusion is drawn from this auxiliary obstruction.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
