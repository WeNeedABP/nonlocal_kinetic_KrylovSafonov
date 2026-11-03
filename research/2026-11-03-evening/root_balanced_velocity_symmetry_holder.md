# Balanced orthogonal velocity symmetries imply interior regularity

Date: 3 November 2026. Author: /root.
Status: complete proper-class candidate; independent reconstruction requested.
Abbreviation: BVS. The unrestricted target remains unresolved.

This extends RCG from central inversion to a fixed collection of orthogonal
symmetries with zero average. The collection need not contain minus the
identity. The original kernel remains completely arbitrary within the
saved increment-even stable-comparable class.

## BVS1. Precise extra premise and conclusion

Retain the exact original bounded classical solution f, source h, domains
and stable constants. Put sigma=2s and q=1+sigma. Let R_1,...,R_m be fixed
orthogonal d by d matrices, and let p_j>=0 have sum one, such that

    sum_j p_j R_j=0.                                      (BVS1)

Assume there is a C1 center b(t,x) with

    |b|<=1/8,                 ||D_x b||<=L,

and, whenever |w|<7/8,

    f(t,x,b(t,x)+R_j w)=f(t,x,b(t,x)+w) for every j.       (BVS2)

There is no bound on b_t. For structural beta>0 and C,

    ||f||_(C^(beta/q)(target))
         <=C(1+L)^(beta/sigma)(||f||_infinity+||h||_infinity).
                                                               (BVS3)

The constants and exponent may be chosen independently of m, the p_j,
and the individual R_j. The extra identity BVS2 is essential. Nothing in
the original problem guarantees it.

One example beyond central inversion is invariance under rotation by
120 degrees in a two-dimensional velocity plane, in dimension d=2:
take Id,R,R^2 with equal weights. Their sum is zero although the group
does not contain -Id. More generally a finite orthogonal group with no
common nonzero fixed vector has zero group average, as verified below.

## BVS2. Actual-source transport identity

Set G(t,x,w)=f(t,x,b(t,x)+w), A=D_x b and a=b_t+A b.
The exact source identity from RCG is

    Tf(t,x,b+w)=G_t+(b+w).D_xG-(a+A w).D_wG.             (BVS4)

Since each R_j is FIXED in time and position, differentiating its solution
identity gives

    G_t(t,x,R_jw)=G_t(t,x,w),
    D_xG(t,x,R_jw)=D_xG(t,x,w),
    D_wG(t,x,R_jw)=R_j D_wG(t,x,w).                       (BVS5)

Apply BVS4 at the ACTUAL source b+R_j w, substitute BVS5 and average:

    sum_j p_j Tf(t,x,b+R_jw)
       =(partial_t+b.D_x)G-(Abar w).D_wG,
    Abar=sum_j p_j R_j^T A R_j.                           (BVS6)

Both the w.D_xG contribution and the full a contribution cancel by BVS1.
In particular b_t cancels exactly. The surviving matrix satisfies

    ||Abar||<=sum_j p_j ||A||<=L.                         (BVS7)

No symmetry of A, commutation of A at different times, or derivative of
A is used. Central inversion is the special case {Id,-Id} with equal
weights, in which Abar=A.

## BVS3. The stable extremal interval is unchanged

Take the same radial cutoff as RCG: chi=1 on B_(13/16), supported in
B_(7/8), and Ghat=chi G extended by zero. Orthogonality and BVS2 make
Ghat invariant under each R_j globally. At source |w|<3/4, first truncate
the TRUE original tail at mark radius 1/16. Local classical continuity
then extends the a.e. extremal inequalities to all relevant source
points. Restoring the bounded cutoff tail costs at most C Lambda M.

The isotropic stable extremal class is invariant under every orthogonal
mark change, so

    M^+ Ghat(R_j w)=M^+ Ghat(w),
    M^- Ghat(R_j w)=M^- Ghat(w).

Averaging the upper and lower inequalities separately therefore yields

    M^-Ghat-H_* <= (partial_t+b.D_x)G-(Abar w).D_wG
                                    <=M^+Ghat+H_*,
    H_*=||h||_infinity+C Lambda M.                        (BVS8)

No original coefficient at one source is equated with any other source.
This argument uses their common extremal interval and the actual solution
identities only. The bounded true far exterior is never assumed continuous.

## BVS4. Complete reduction to the audited RCG estimate

Follow x_s'=b(s,x_s) backward from the chosen final source, on

    H0=min(1/16,log(51/50)/(1+L)).

Let P_s'=-Abar(s,x_s)P_s and P_t=Id. By BVS7 both P_s and its inverse
have norm at most 51/50 on this strip. For

    U(s,y)=Ghat(s,x_s,P_s y),

the ordinary derivative U_s is exactly the middle expression in BVS8.
The linear mark change preserves increment evenness and gives the same
fixed stable bounds as RCG11. All source-ball and cutoff margins of RCG4
are unchanged. No invariance of U under the original R_j is needed after
this reduction; in particular no commutation assumption on P_s is hidden.

The finite-cutoff ordinary parabolic theorem VRH2--4, rescaled at velocity
radius min(1/512,(H0/2)^(1/sigma)), gives the uniform physical velocity
Holder premise with constant C[(1+L)^(beta/sigma)M+H]. Applying the inherited
VM25 velocity-to-joint interpolation on the ORIGINAL kinetic equation gives
BVS3. In particular the time bridge does not differentiate the moving
center. Every constant and all domain buffers are precisely those already
checked in RCG, with A replaced by the equally bounded Abar.

## BVS5. Why finite groups with no fixed vector satisfy BVS1

For a finite orthogonal group H let P=|H|^(-1) sum_(R in H) R. For every
Q in H, multiplication permutes the group, so QP=P. Thus the image of P
lies in the common fixed subspace. Conversely P fixes every common fixed
vector. Since transpose also permutes H, P^T=P; and the preceding facts
give P^2=P. Hence P is the orthogonal projection onto that subspace. It
is zero exactly when the common fixed subspace is zero. This elementary
argument supplies BVS1 without any representation-theoretic assumption.

## Dependencies and scope

- RCG: root_reflection_center_graph_holder.md,
  b8c41cd05eab40f9d0088b3f62fd8ec48707d37d, independently reconstructed in
  counter_audit_reflection_center_graph.md,
  3e12c2318a1e74c047fdc9463223a1cf5e53f158.
- VRH ordinary proof and VM25/VSI interpolation: the exact versions listed
  in RCG7 and the current source index. The general conditional
  velocity-to-joint implication predates this window.

The new part is the balanced orthogonal-source average and its matrix
Reynolds average. This permits solution symmetries without central
inversion. It does not handle a general solution or a position-dependent
family of symmetry matrices; differentiating such matrices would create
additional terms absent from BVS5.
