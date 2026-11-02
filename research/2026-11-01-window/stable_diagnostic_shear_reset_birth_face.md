# A backward Student shear reset retains a fine receiving face

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact covariance-face calculation; independent audit requested.
It diagnoses a proposed chronological reset, not the target or an
actual evolving-law counterexample.

## SRB1. The current cancellation and the hidden fine coordinate

Let A0=diag(S^2 I,R^2 I), J=[[0,I],[0,0]], and define the backward
shear at age a>=0 by

 A_(-a)=exp(-aJ)A0 exp(-aJ^T)
       =[[S^2 I+a^2 R^2 I,-a R^2 I],[-a R^2 I,R^2 I]].

For a moving physical time with a=t_end-t, A'=JA+AJ^T. The exact
full-phase Student identity P_St=-D_(JA+AJ^T)F therefore cancels the
moving-background derivative. This algebra is valid, with all other
observation parameters fixed. It does not pay an initial entropy face.

If (U_x,U_v) is the original diagonal Student noise, this observation
adds (U_x-a U_v,U_v). Its observed combination x+a v is therefore
the physical X+a V plus U_x alone. It resolves that focal coordinate
at scale S, even though its spatial marginal scale is of order aR.
The ordinary diagonal coarse bound ASR cannot be applied on the basis
of that marginal scale.

The inverse covariance gives, for every physical vertical increment w,

    (0,w)^T A_(-a)^(-1)(0,w)
                   =|w|^2[R^(-2)+a^2/S^2].        (SRB1)

Thus its effective resolution in the physical receiving direction is
R_eff=[R^(-2)+a^2/S^2]^(-1/2), of order S/a when aR>>S.
The fixed original marginal velocity scale R does not remove this
conditional precision.

## SRB2. The cap-correct fixed-mark receiving logarithm

Fix a nonzero physical vertical increment z=(0,w), let h tend to zero,
and use exactly the static cap-correct pair

    mu_h=(1-h)delta_0+h delta_z,   nu_h=delta_z,
    h nu_h<=mu_h.

Observe it through the degree-three full-phase Student of covariance
A_(-a), in dimension D=2d. Let r_h be the observed ratio. After
whitening and writing y=z+A_(-a)^(1/2)u, it has the exact form

    r_h(y)=1/[h+(1-h)k(u+z_h)/k(u)],
    z_h=A_(-a)^(-1/2)z,
    k(u)=c_D(1+|u|^2)^(-(D+3)/2).

If |z_h|^(-(D+3))=o(h), then for every fixed u the non-h term in
that denominator is o(h). Since r_h<=1/h, dominated convergence
against k(u)du proves

  integral k_A(y-z)log(1+r_h(y))dy / log(1/h) ->1.  (SRB2)

The corresponding incoming integral stays bounded:

    integral k_A(y)log(1+r_h(y))dy
       <=integral k_A(y)r_h(y)dy<=1/(1-h)<=2.

Consequently the receiving-minus-incoming jump test also has the
full logarithmic leading term. No qualitative entropy monotonicity
under anisotropic blur is used.

Take a=c h with fixed c>0 and fixed R. Both spatial choices relevant
to the current criteria satisfy the condition in SRB2:

* S=h^(1+1/sigma) gives |z_h| of order h^(-1/sigma), and D+3>sigma;
* S=h^(3/2) gives |z_h| of order h^(-1/2), and D+3>2.

Therefore a current-canceling reset over an age comparable to h has
a logarithmic receiving face at both these fine spatial scales.
This is the existing JBO mechanism in the exact shear covariance.

## SRB3. Scope of the obstruction

The current can indeed be removed from a moving-observation identity.
What remains is a correlated focal observation whose initial value
and physical source tests are not paid by a diagonal spatial marginal
bound. Along it the physical vertical collision precision is also
R_eff^(-sigma), not R^(-sigma). At the natural scale, its h-weighted
size can be bounded, but the fixed-mark source logarithm above remains.

The two-atom pair is a static test of the required receiving estimate;
it is not asserted to arise from the original cohort law. The note
does not disprove a chronological estimate using additional actual
lower-activity information. It identifies the exact face such an
estimate must control rather than discarding it after the shear
current cancellation.
