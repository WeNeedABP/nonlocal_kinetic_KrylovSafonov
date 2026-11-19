# The nonlinear current-target frame is paid in the feature carrier

Date: 2026-11-19. Author: `/root/adjoint_duality`. The finite entrance Bregman refinement was suggested independently by `/root` and checked below.

Status: exact Gaussian first-variation stability, actual root-capacity frame bound, and finite entrance correction. This resolves the particular nonlinear first-variation debt left by the fixed-test lemma. A complete physical current-target rectangle must still match the genuine material and collision source terms.

## 1. Sources and one fixed coloured prior

The complete fixed-test predecessor `challenge_fixed_test_current_target_frame_capacity.md`, blob `aec388725c0d489ade58fc704d4674a0828b3301`, was read. Its F7 retains the change of nonlinear first variations. The exact sender identity is also B9 of `duality_square_root_endpoint_birth_and_literal_sender_source.md`, blob `e9dc71a33a7e8d0e469b9fce080e7cac1088e179`, with independent audit `ab7ad884e17ca003e60efa8a45035fe632a187c4`.

Let mu be a finite incoming history measure, with phase centre Z(z). It includes the actual latent row data. Let `0<=g_i(z)<=1` and `nu_i=g_i mu`, i=0,1, with total feature mass M. For a positive Gaussian heat matrix C write K for observation by covariance 2C. Let L be the actual current direction and let K' be observation by heat matrix `C+qLL^T`. The same original prior is used in both frames.

Set

    n_i=K nu_i,  n_i'=K' nu_i,
    n=n_0+n_1,  beta=n_1/n,
    phi_0=beta^2, phi_1=(1-beta)^2,
    T_i(z)=K^*phi_i(z),

and define primed quantities in the second frame. Thus T_i is the COMPLETE outer first variation of the homogeneous Brier functional

    E(n_0,n_1)=int n_0 n_1/(n_0+n_1).

The original history centre is retained inside the adjoint observation. These are not tests with a frozen posterior.

## 2. Integrated posterior stability uses the correct feature mass

Put `ell=||L^T C^(-1)L||` and `delta=min(q ell,1)`. Gaussian covariance differentiation and L1 contraction give

    sup_z ||K'(z,.)-K(z,.)||_TV<=C_d delta.                 (N1)

Equivalently one may use the relative Gaussian entropy and its small-covariance expansion. Both Gaussian covariances here are literal twice-heat matrices; fixed factors two are absorbed only in C_d.

Consequently

    sum_i ||n_i'-n_i||_1<=C_d M delta.                      (N2)

Pointwise,

    n |beta'-beta|<=|n_1'-n_1|+|n'-n|.

Since both Brier first variations are 2-Lipschitz functions of beta,

    int n |phi_i'-phi_i|<=C sum_j ||n_j'-n_j||_1
                                      <=C M delta.        (N3)

The full outer difference splits as

    T_i'-T_i=(K'-K)^*phi_i'+K^*(phi_i'-phi_i).

The first term is uniformly at most C delta. Conditional Jensen for the second, followed by `|phi_i'-phi_i|^2<=|phi_i'-phi_i|`, gives

    sum_i int |T_i'-T_i|^2 dnu_i <=C_d M delta.             (N4)

The harmless delta-squared term was bounded by delta. This is an INTEGRATED estimate in the actual feature carrier `nu_i=g_i mu`. A uniform derivative bound at every rare source is neither used nor asserted. If M=0 the estimates are interpreted separately by the elementary mass bound below.

## 3. Actual signed feature change and the full nonlinear frame

At the SAME current mark q let `G_i` be the actual POST-current feature, at the current physical time. It is not a future-target feature at t+r. Define, conditionally on the incoming history and q,

    m_i=E[G_i-g_i],
    r_i=E[(sqrt(G_i)-sqrt(g_i))^2],
    c(q)=sum_i int r_i dmu.

The exact root identity is

    m_i=2sqrt(g_i) E[sqrt(G_i)-sqrt(g_i)]+r_i.              (N5)

It is this factor sqrt(g_i) that prevents a wrong-carrier substitution. Using N4 and Cauchy–Schwarz gives

    |sum_i int m_i(T_i'-T_i)dmu|
        <=C sqrt(M c(q) delta)+C c(q).                     (N6)

The r_i term uses only `|T_i'-T_i|<=1`. In contrast, replacing N5 by an unweighted bound on |m_i| and then using an unweighted mu norm would not follow from N4.

For the stable clock measure `nu(dq)=c_a q^(-1-a)dq`, `a=sigma/2<1`, the needed radial integral is

    int min(q ell,1)nu(dq)
          =c_a ell^a[1/(1-a)+1/a].                         (N7)

Its finiteness is crucial: the nonlinear posterior estimate lost one power of delta relative to the fixed-test estimate, but the actual stable-clock range is exactly sufficient. If `C_cap=int c(q)nu(dq)<infinity` and the feature mass is at most a fixed M_bar, N6 yields

    full nonlinear frame debit
       <=C sqrt(M_bar C_cap) ell^(a/2)+C C_cap.             (N8)

Every q is retained, with its original row and endpoint feature. A q-dependent actual incoming measure is also permitted if its mass bound and capacity are the ones in N8; the two covariance frames must use that SAME measure at each q.

## 4. The finite entrance variation has a capacity-sized concavity remainder

Let

    h_i=E[sqrt(G_i)|incoming history,q],
    v_i=Var(sqrt(G_i)|incoming history,q).

The actual square-root bridge starts with feature `h_i^2`. Its entrance change is exactly

    h_i^2-g_i=m_i-v_i,     0<=v_i<=r_i.                     (N9)

For any old and new two-component densities with positive old total, the Brier Bregman identity is

    E(n_new)-E(n_old)-DE(n_old)[n_new-n_old]
       =-int n_new (beta_new-beta_old)^2.                  (N10)

The sign is NEGATIVE because the Brier perspective is concave. An elementary normalization inequality gives

    n_new (beta_new-beta_old)^2
       <=sum_i (sqrt(n_i,new)-sqrt(n_i,old))^2.             (N11)

The constant ONE is useful. Put u=(sqrt(n_0,old),sqrt(n_1,old)) and v=(sqrt(n_0,new),sqrt(n_1,new)). The posterior difference factors as det(u,v)(u_0 v_1+u_1 v_0)/(||u||^2||v||^2). The cross sum is at most ||u||||v|| by Cauchy–Schwarz. Hence the left side is at most det(u,v)^2/||u||^2, which is at most ||v-u||^2. This proves N11, including its zero-total conventions.

A common observation channel contracts Hellinger distance. Before observation,

    sum_i int |h_i-sqrt(g_i)|^2 dmu
                  =c(q)-sum_i int v_i dmu.

This is the exact conditional variance decomposition, not merely Jensen. The absolute Bregman remainder after the SAME K' observation is at most the displayed quantity. The linear v_i debit in N9 is at most sum_i int v_i dmu, since the first variations lie between zero and one. Thus the TWO entrance debits together cost at most c(q), with constant one:

    E(K'(h^2 mu))-E(K'(g mu))
              >=sum_i int m_i T_i' dmu-c(q).               (N11a)

This sharp refinement was supplied by `/root/regularisation_challenge` and reconstructed independently. The subsequent covariance-frame replacement N6 still has its own capacity cost; N11a does not delete that separate term.

Combining N11a with N6 proves the finite entrance LOWER bound

    E(K'(h_0^2 mu),K'(h_1^2 mu))
       -E(K'(g_0 mu),K'(g_1 mu))
      >=sum_i int m_i T_i dmu
                   -C c(q)-C sqrt(M c(q) delta).            (N12)

Here T_i is the old-prior first variation in the BASE K frame, not the changed K' frame. This is the source-frame matching that the fixed-test lemma alone did not provide. The case M=0 follows directly from `m_i=r_i` and the mass bound; a vanishing single colour is handled by the continuous posterior convention.

## 5. Strict-future clock and the integrable lag cost

Take `C=b Gamma_(t,r)` with fixed b>0 and L=D_r. The strict future Gramian has

    E[ell^(a/2)]<=C_b r^(-1/2).

The current-target capacity C_cap(t) depends only on the original past and current mark law. The strictly future clock is independent of that data. After taking the uniform covariance/test bounds above, its inverse-moment expectation therefore factors legitimately. No source inequality is conditioned on the complete future clock.

If

    K_cap=E int_0^T C_cap(t)dt<infinity,

integrating the errors in N8 or N12 gives

    total current-target nonlinear frame/entrance debit
        <=C_b sqrt(M_bar T R K_cap)+C R K_cap.              (N13)

The square-root lag singularity is integrable. There is no rare-cohort normalization and no initial velocity moment.

One may first use finite mark selections and the classical native features. The error bounds pass through the full-mark limit by the actual capacity budget. The signed main term `sum_i m_i T_i` must be passed in its genuine original weak generator/source convention; its total variation is not asserted to be controlled by capacity. The physical material derivative and the original collision action still have to be combined with that main term before claiming a complete current-target rectangle.

The new conclusion is specific: BOTH the varying Brier posterior and the finite entrance concavity remainder can be paid by the actual current root capacity in the correct feature carrier. This does not erase the original source or prove the final coarse-face inequality.
