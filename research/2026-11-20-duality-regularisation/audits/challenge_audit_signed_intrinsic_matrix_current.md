# Independent audit of SIM34's signed intrinsic/current decomposition

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the COMPLETE exact source
`notes/mollification_signed_intrinsic_matrix_current_identity.md`,
blob **80564d4adbe4386d7a37b41e7e11a3b1c6f22c7a**. Reconstructed
S7--S14 independently, including the full Piola contraction and the
source-current coefficients. The actual PMG and BIE constructions were
read completely in this window; the relevant Hellinger matrix formula
was rechecked against the opening sections of the no-log source.

**Verdict: NO_GAP_FOUND in the stated fixed-fraction, smooth actual
PMG/carrier scope.** The all-fraction incoming-score integration and
scalar-label transfer are explicitly left open in SIM34 and are not
supplied by this audit.

## 1. Posterior differentiation and the intrinsic cancellation

At fixed incoming parent and row, write `p(v)g_i(v)dv` for the genuine
current feature law. Since differentiating the observation in the
physical velocity direction is minus differentiation in v, input
integration by parts gives

    div_D R_i=E_i[div_v R+R grad_v log(pg_i)]-R_i s_i.

No derivative of the measurable dependence of the frozen row on its
incoming physical parent occurs. The `-R_i s_i` is the quotient
derivative of the actual feature posterior. With
`s_1=ell+d/2`, `s_0=ell-d/2`, it gives exactly

    div_D(R_1-R_0)+(R_1-R_0)ell
       =E_1 L_1-E_0 L_0-[(R_0+R_1)/2]d.

The final term cancels the intrinsic part of the quadratic Hellinger
matrix action. Its coefficient is Q/8 in the convention where the
underlying PMG covariance per ds is `theta J^2`. This leaves the
scalar posterior mean of theta/Q as in S9.

## 2. The Piola contraction has the stated transpose and determinant

Use `partial_(v_l)=theta^(-1/2)(J^(-1))_(ml)partial_(B_m)` and
`R=(theta/Q)(J^2-I)`. Differentiating the first J in J^2 contracts
`(J^(-1))_(ml)J_(nl)` to delta_mn and produces `div_B J`.
Differentiating the second J uses the Hessian symmetry

    partial_m J_(nl)=partial_n J_(ml)

and gives `J grad_B logdet J`. Thus

    div_v R=(sqrt(theta)/Q)[div_B J+J grad_B logdet J].

The true transformed current density has logarithmic derivative

    grad_v log(pg_i)=theta^(-1/2)J^(-1)
       [-B/s+b-grad_B logdet J+m_i].

The determinant terms combine as
`J-(J-J^(-1))=J^(-1)`, proving the exact D_J of S10. In particular
the incoming score remains `-B/s`; replacing it by an independent
Gaussian score would change this identity.

## 3. The actual height current changes J-J inverse into J+J inverse

The feature/velocity cross bracket contributes the current

    mathsf J_i=n_i E_i[sqrt(theta)Jm_i].

Since `DT_0=(T_0/2)d`, `DT_1=-(T_1/2)d`, its tested contribution is
minus one quarter of the difference of these posterior currents,
weighted by e d. The intrinsic matrix contribution has plus one
eighth times `sqrt(theta)(J-J^(-1))m_i`. Their sum therefore has
minus one eighth times `sqrt(theta)(J+J^(-1))m_i`, exactly S11.
The old matrix/current completion cannot also be spent after this
reorganization; SIM34 expressly forbids that duplicate allocation.

## 4. Source completion constants

Let `K=J+J^(-1)` and `||K||<=C_J`. Under each actual colour posterior,
Cauchy--Schwarz and then the two-colour Cauchy inequality give

    E_0[sqrt(a)|m_0|]+E_1[sqrt(a)|m_1|]
       <=sqrt(2 abar [E_0|m_0|^2+E_1|m_1|^2]).

The source normalization in S12 is

    S_m=(1/(4 chi))int e[E_0|m_0|^2+E_1|m_1|^2].

Combining these formulas with the factor 1/8 in S11 yields exactly

    |current|<=C_J sqrt(chi Q I_a S_m/8).

Completing its scalar square with `(1-rho)S_m` costs
`chi C_J^2 Q I_a/[32(1-rho)]`; the remainder is rho S_m. Thus the
coefficient in S14, including its factor four, checks. For a plain
inverse power `beta=p(p+1)|grad U|^2/(2U^2)` and
`|m|^2=p^2|grad U|^2/U^2`, so chi=p/(p+1) exactly. For EBI/ICT
one must use their allocated chi after reserving their declared
positive source; SIM34 does so rather than charging it twice.

## 5. Scope and next obligations

All integrations by parts can be made with compact current-variable
cutoffs on a fixed closed fraction interval inside (0,1). Removing
them requires the stated integrability or keeping their boundary
terms. The note does not infer a uniform all-fraction bound from a
fixed-fraction identity.

The derivative part of D_J and `(J-J^(-1))b` have intrinsic energies,
but their use still requires an actual constant comparison with the
epsilon-weighted reserve. The term `(J-J^(-1))B/s` is singular near
s=0 if its absolute square is taken. Its signed conditional form
remains to be analyzed. Finally the scalar posterior label theta/Q
still varies among incoming parents. NWR controls a frozen native
row profile, not an unidentified operational posterior. These are
real remaining mathematical obligations, correctly retained in SIM34.
