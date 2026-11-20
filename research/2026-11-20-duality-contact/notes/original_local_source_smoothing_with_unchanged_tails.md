# LSS35 — Stagewise full-phase smoothing with the same row and unchanged far receivers

20 November 2026. Author: `/root/original_law`.
**Local approximation lemma; independent audit requested.**
This supplies an additional finite-stage regularization when a smooth
full-phase obstacle is useful. It does not assume C2 regularity in x in
the target, does not smooth the original coefficients, and does not
provide a uniform native C2 bound. The exact unrestricted target remains
open.

The immediate application is the auxiliary contact/cofactor decomposition
in CFE35 v2,
`original_cofactor_label_entropy_and_face_transfer.md`, blob
`38e3c64482220bb167a226d5a15e11b014f23846`. The source and native normalization
errors must be paid in the order below before using that decomposition.

## 1. Local classical scope and a supported perturbation

Fix ONE original classical stage f and one compact source/contact region
K, contained with positive margins in its classical domain. On a larger
compact neighborhood assume exactly the usual finite-stage classical
regularity used here: f, `partial_t f`, `grad_x f`, `grad_v f`, and
`D_v^2 f` are continuous. Their bounds may depend arbitrarily on this
stage. Outside the classical region the original receiving values need
only be bounded and measurable.

The original row is

    L_k f=(1/2) integral delta_w^2 f k(t,x,v,w)
                                      |w|^(-d-sigma)dw,
    lambda<=k<=Lambda,       k(w)=k(-w),       0<sigma<2.

Choose a smooth cutoff chi(t,x,v), equal to one on a neighborhood of the
ENTIRE contact compact and its small translations, with compact support
strictly inside the larger classical region. Its velocity support is a
fixed finite compact; in particular its transition occurs before any
Borel-only velocity exterior. For a standard smooth spatial mollifier
rho_e, define, wherever chi is supported,

    f_bar_e(t,x,v)=integral rho_e(y)f(t,x-y,v)dy,
    q_e=chi(f_bar_e-f),       f_e=f+q_e.                  (L1)

Take e smaller than the fixed spatial margin. Extend q_e by zero outside
the cutoff support. It is a well-defined C1(t,x), C2(v) perturbation,
because chi vanishes on a neighborhood of the boundary where f might no
longer be classical.

On the neighborhood where chi=1, f_e is smooth in x, C1 in t, and C2 in v,
with all mixed spatial/velocity derivatives needed for a full phase
Hessian. In particular it is C2 in the FULL phase there. Its x-Hessian
bound is finite at this stage but can diverge as e decreases.

For every (t,x) and every velocity outside the fixed cutoff support,

    f_e(t,x,v)=f(t,x,v).                                 (L2)

Thus all farther original velocity receiving values are literally
unchanged. The construction is not a convolution of the Borel exterior.

## 2. Uniform operator convergence without commuting a coefficient

Uniform continuity on the chosen classical compact gives

    ||q_e||_infty+||grad_v q_e||_infty
       +||D_v^2q_e||_infty+||Yq_e||_infty ->0,            (L3)

where the norms of the supported differences can be taken globally on
the relevant t,x projection and all v. For Y use spatial convolution of
the continuous original `f_t` and `grad_x f`, together with the fixed
cutoff derivatives. For the velocity norms, differentiate the cutoff
and the spatial convolution; no original x-Hessian is used.

For every admissible original even row, at every retained source,

    |L_k q_e|
       <=C_(d,sigma) Lambda
              [||D_v^2q_e||_infty+||q_e||_infty].        (L4)

Split the actual paired integral at |w|=1. The inner part is bounded by
`||D_v^2q_e|| |w|^2`, and the outer by `4||q_e||`. The two radial
integrals are finite because `0<sigma<2`. This is an estimate for the
SAME row at the SAME source, including every mark. It is not a statement
that L_k commutes with spatial convolution.

If the original equation is `Yf-L_k f=h`, then the perturbed field obeys

    Yf_e-L_k f_e=h_e,
    h_e=h+(Y-L_k)q_e,
    ||h_e-h||_infty ->0                                (L5)

on the retained source region, uniformly over the row class in the
operator error. The original row, ellipticity constants, increment
evenness, and full receiving domain have not changed. Outside the
perturbation's source support the equation is the original one except
for its explicitly bounded receiving perturbation, already covered by L4.

## 3. Order of choice on a native classical diagonal

Suppose W_n is a native classical stage with parameter alpha_n and
`||h_n||/alpha_n ->0` on every required fixed source compact. First fix
that stage, the complete legal contact compact, and the larger cutoff
region. Then choose its spatial mollification width e_n so small that

    ||(Y-L_(k_n))(W_n^(e_n)-W_n)||_infty
                                      <=alpha_n eta_n,
    ||W_n^(e_n)-W_n||_infty <=zeta_n,                    (L6)

where `eta_n ->0` and `zeta_n/alpha_n ->0` are prescribed. L3--4 allow
both conditions simultaneously. If a fixed-alpha classical index j is
kept separately, make this choice after j and let its errors tend to
zero before taking alpha to zero.

Hence the normalized original source remains small:

    ||h_n^(e_n)||/alpha_n
                         <=||h_n||/alpha_n+eta_n ->0.    (L7)

There is no quantitative lower bound on e_n and no claim that the full
phase Hessians are uniformly bounded across n. Subsequent envelope
smoothing is performed at each resulting finite classical stage, before
the native limit, just as in the existing contact-safe procedure.

The contact compact must be selected with a small fixed perturbation
margin. The global height changes below are uniformly small and preserve
the same coercive lower floor and local upper witnesses with that margin.
Thus the resulting contacts stay in the cutoff-one region. One does not
choose a cutoff which is legal only for the unperturbed contacts and then
assume the new contacts remain there.

## 4. Raw heights, union heights, and native separated colours

The raw individual heights change by at most

    |R_(i,n)^(e_n)-R_(i,n)|<=zeta_n/alpha_n.             (L8)

On the finite receiving support, let M_n bound |W_n|. Then

    |[W_n^(e_n)(1-W_n^(e_n))-W_n(1-W_n)]/alpha_n|
       <=[(1+2M_n)zeta_n+zeta_n^2]/alpha_n.             (L9)

Choose zeta_n even smaller if necessary so that L9 tends to zero.
This requires only finite-stage bounds. Outside that support the union
height is unchanged. The same bounded Lipschitz feature compositions
change by at most their Lipschitz constant times zeta_n.

For example an original global bound

    -alpha_n ell_n<=W_n<=1+alpha_n ell_n

becomes the same bound with `ell_n+zeta_n/alpha_n` in place of ell_n.
Thus its logarithmic-power receiving floor keeps the same structural
form, with a vanishing additional constant. The whole-obstacle cutoff
construction of NLR can be repeated with this paid floor and the common
contact margin.

No exact unit alpha_n-Hölder seminorm is asserted for the smoothed field.
The original sharp limit U_alpha and its exact normalization are retained.
If `||W_n-U_(alpha_n)||<=delta_n` on the declared source compact, then

    |W_n^(e_n)(t,z)-W_n^(e_n)(t,z')|
       <=d_0(z,z')^(alpha_n)+2delta_n+2zeta_n.            (L10)

The anchors change by at most zeta_n. At fixed alpha their original
limits therefore remain the same. On a direct diagonal choose
`delta_n+zeta_n=o(alpha_n)`; this is available by the prescribed original
classical index order and L6.

In particular suppose two new contacts have opposite own raw heights at
most a fixed H. Their values differ by at least `1-C_H alpha_n`.
Using L10 gives

    d_0(z_0,z_1)^(alpha_n)
          >=1-C_H alpha_n-2delta_n-2zeta_n,
    d_0(z_0,z_1)>=exp(-C_H-o(1)).                       (L11)

Thus bounded-height opposite colours retain their uniform same-time
separation. Equivalently L8 transfers each bounded new own-height
sequence to a bounded original own-height sequence, so the SAME EPI/EHT
joint lower-trace limits still place it in the corresponding disjoint
native finite domain. The regularization does not require a new or
unrelated native sublevel limit.

## 5. The actual birth can be retained or rederived

All nonlinear chain identities are applied to the new literal field
W_n^(e_n), with its same original row and new source L5. Its full original
birth is therefore

    B_n^(e_n)=alpha_n^(-1) integral |Delta W_n^(e_n)|^2
                                                   k_n nu.

NLR's positive birth identity holds exactly with this B and the source
error already paid by L7. There is no need to assign the old field's
receiver resource to the new one.

If an application needs numerical closeness of the two births as well,
that can also be arranged at the fixed stage. Write q=W_n^(e_n)-W_n and
`G_n=sup_K Gamma_(k_n)(W_n)<infinity`. Boundedness of the original field
and its local classical velocity derivatives make G_n finite. Moreover

    sup Gamma_(k_n)(q)
         <=C Lambda[||grad_v q||_infty^2+||q||_infty^2]
         =:g_n(e_n) ->0.

Cauchy--Schwarz in the complete original mark integral gives

    sup_K |B_n^(e_n)-B_n|
       <=alpha_n^(-1)[2sqrt(G_n g_n(e_n))+g_n(e_n)].      (L12)

Choose e_n still smaller to make this as small as desired. The constant
G_n need not be uniformly bounded in n; the choice occurs after the stage.
This optional comparison is not used to replace the exact new-field
birth in its source equation.

## 6. What this permits and what it does not

LSS permits replacing each already classical native field by a source-
equivalent field which is C2 in full phase near every used contact, while
retaining the same row, unchanged far receivers, small normalized source,
the sharp limiting anchors, and separated bounded-height colours. Thus
the auxiliary smooth-obstacle contact/cofactor calculation in CFE can be
made on a separately justified approximating diagonal.

It does not supply a uniform native phase Hessian bound. It does not make
the limiting cofactor absolutely continuous or remove the off-contact
face current. Every matrix or entropy passage still has to retain the
defects identified in CFE. The approximation repairs a finite-stage
regularity premise only; it is not a new mixing estimate.
