# Paired Gaussian base reassignment leaves an O(p) fluctuation clock

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **SMR37**.
Status: proved same-prior row reassignment with explicit remaining paired
means. Those means are not paid here.

## 1. Sources and shared input

Use BRH37, exact `3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`,
audited at `b86170073b4fb72033fa2e21451333051ef418ba`; RCD37,
exact `445f86586419687d3687c5f6a24e4fb1b6f72060`, audited at
`fbac3e00ba3dc07146bae90978323880661bb3d1`; and RCL37,
exact `d7b4e7cc09fbd3a5bd4d2610c5500bb299409a88`, audited at
`cb3a10aa04886ba9085a759fb58fd866ae1f2da3`.

The root supplied the negative-power-mean reassignment and its O(p)
large-mark error. This author checked it and supplied the paired
Gaussian-semiconvexity/KL estimate that gives the necessary small-mark
quadratic factor. The two pieces below are one exact allocation, not
independent discoveries of the same estimate.

## 2. Same actual source and row

Use one positive BRH slot with original mu, nu=g mu, 0<=g<=G_max,
P=K_Gamma mu, A=K_Gamma nu, R=A/P, B=K_Gamma(R^(p-1)), and
rho_z(dy)=K_Gamma(y-z)R(y)^(p-1)dy/B(z). Write M=mu(1),
0<p<=1/4, epsilon=p/(2-p), r=(1-p)/(2-p), eta_p=p/(1-p).
The original physical row q(z,w) is even and satisfies

    a_0<=q(z,w)<=b_0, Q=b_0-a_0.

Let h=Lw and define at each source

    A_h(y)=[R(y+h)/R(y)]^p,
    T_h(z)=[B(z)/B(z+h)]^epsilon,
    M_h(z)=T_h(z)^(1/r),
    j_h(z)=1+(1-p)E_(rho_z)A_h-(2-p)T_h>=0,
    Phi(T)=1+(1-p)T^(1/r)-(2-p)T>=0.                 (S1)

The actual base-row posterior is

    b_w(y)=K_Gamma(q(.,w)mu)(y)/P(y),
    bhat_w(z)=E_(rho_z)b_w(Y).                         (S2)

Both lie in [a_0,b_0], and both are unchanged when w is replaced by
-w. RCD's relaxed original row current has the EXACT paired form

    S_pair(w)=int B(z)nu(dz){(1-p)E_(rho_z)
                  [b_w(Y)(A_h+A_(-h)-2)]
                         +(2-p)q(z,w)(2-T_h-T_(-h))}. (S3)

It retains the same old prior and decision. The actual current has,
in addition, RCD's nonnegative true receiving and map terms (or VSL's
retained source birth in its own allocation). They are not spent below.

## 3. Small marks: the paired negative incoming part has a base KL bound

Put

    B_P(y,h)=log[P(y+h)P(y-h)/P(y)^2]
                                  +|Gamma^(-1/2)h|^2. (S4)

The logarithm of a positive Gaussian convolution has Hessian at least
-Gamma^(-1), so B_P>=0. Applying the same Gaussian semiconvexity to
the COLORED convolution A, before dividing by P, gives

    A_h(y)A_(-h)(y)>=exp[-p B_P(y,h)],
    (2-A_h-A_(-h))_+<=p B_P(y,h).                     (S5)

The first line is a product of the original observed ratios, not a
lower bound on a resampled source. The second uses arithmetic-geometric
mean and 1-exp(-x)<=x.

There is an exact integrated base identity

    int P B_P=M|Gamma^(-1/2)h|^2
                  -D(P||P(.+h))-D(P||P(.-h))
                 <=M|Gamma^(-1/2)h|^2.               (S6)

Here D is relative entropy for equal finite masses. Each shifted
entropy is finite and nonnegative: Gaussian data processing bounds it
by M|Gamma^(-1/2)h|^2/2. This argument needs no source-position moments.
The negative parts of its logarithmic integrands are integrable, so the
displayed signed identity is legitimate.

Use `b_w X>=a_0 X-Q X_-` with X=A_h+A_(-h)-2 in S3, and integrate
the actual source weight. Since `int nu B E_rho F=int P R^p F`,
S5--S6 prove

    S_pair(w)>=a_0 Bcal_pair(w)+Mean_small(w)
                     -p Q G_max^p M|Gamma^(-1/2)h|^2, (S7)

    Mean_small(w)=(2-p)int B(q-a_0)
                                  (2-T_h-T_(-h))dnu, (S8)

where Bcal_pair=int B(j_h+j_(-h))dnu is the original BRH relaxed
pair. The discarded factor 1-p only improves the error. The remaining
mean is nonnegative if the two unconstrained receiver ratios T_h and
T_(-h) sum to at most two. Its opposite sign is deliberately retained.

## 4. Large marks: exact negative-power normalization

For each source and oriented h, the actual identity

    E_(rho_z)(M_h/A_h)^(1/eta_p)=1                  (S9)

follows by substituting a=R^(p-1) into B(z+h)/B(z). Therefore

    E_(rho_z)(M_h-A_h)_+<=eta_p M_h,
    E_(rho_z)A_h>=M_h.                               (S10)

For the first line set x=A_h/M_h and use
`(1-x)_+<=eta_p x^(-1/eta_p)`; the second is Jensen. Thus

    E b_w(A_h-M_h)
       >=a_0(E A_h-M_h)-Q eta_p M_h.

Substitute this for both signs of h in S3. Since
`(1-p)eta_p=p`, the result is

    S_pair(w)>=a_0 Bcal_pair(w)+Pos_large(w)
                  +Mean_large(w)-pQ int B(M_h+M_(-h))dnu, (S11)

    Pos_large=int B(q-a_0)[Phi(T_h)+Phi(T_(-h))]dnu>=0,
    Mean_large=(1-p)int B(M_h+M_(-h)-2)(bhat_w-q)dnu.  (S12)

The single bhat_w in this paired expression is valid because the
ORIGINAL row is even, so b_w and its old rho expectation do not change
with the sign of h. No evenness of A_h, T_h, or rho is assumed.

The exact mass identities in BRH give

    int B M_h dnu<=int B E_rho A_h dnu
                        =I_h<=G_max^p M.              (S13)

Hence the error in S11 is at most 2pQ G_max^p M per paired mark.
The possibly large pointwise M_h is not bounded by an invented source
constant; it is integrated with its actual old Euler weight in S13.

## 5. All-mark fluctuation allocation and the remaining means

Assume the physical scalar-block geometry
`L^T Gamma^(-1)L=kappa^2 I_d`. Use S7 for |kappa w|<=1 and
S11 for |kappa w|>1. Integrate the paired identities with
`dm=nu_sigma(dw)/2`. The total error is bounded by

    C_(d,sigma) p Q G_max^p M kappa^sigma,              (S14)

because the small part integrates |kappa w|^2 and the large part
integrates a constant. The SAME a_0 Bcal is retained across both
regions, so BRH's Fisher reserve is allocated once over every mark.

What remains, in addition to the untouched actual receiving/source
resources, is exactly Mean_small on the first region and Mean_large
on the second, plus the nonnegative Pos_large. This is not a bound
for the complete rough row by O(p): SPO/RCS preclude such a conclusion
under their declared static old-source assumptions. It is only the
FLUCTUATION part of a precise reassignment that now has an O(p) clock.

The small-mark residual is a linear paired mean of the same optimal
receiver ratios T=v_star/v, aligning with the literal source curvature
and true receiving surplus. The large-mark residual uses their power
M=T^((2-p)/(1-p)) and the original posterior row difference. Neither
residual has been paid here. They must be treated with the actual
selected source constraint, its full exterior and reference margin,
and any retained nonlinear chain birth; an unweighted height bound
does not by itself control these amplified means.

All signed identities may first be used on finite common annuli.
The nonnegative pieces and S14 have their stated full stable meanings.
No divergence is hidden by separating opposing infinite raw terms.
