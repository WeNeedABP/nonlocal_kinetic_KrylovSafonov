# Filtered overlap noise averaging preserves the Osgood exponent

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **FOA37**.
Status: proved conditional-component averaging lemma; independent audit
requested. A physical/copy current must FIRST be bounded by the old-loss
noise integral below. No such full-current bound is asserted here.

## 1. Exact sources and the nonnegative old loss

Use FBO37, `166b2fe9a732d3364fcf53deaa3ccc0375588b5e`, with audit
`ee5e61683cc9106571fe60f153240ece1652e315`; PAT37,
`27ede46d9aedd365c5cbe58ebed36077be8ba077`, with audit
`92588203293cd3ed2efccdbfdc8e4af05f33599f`; EAM37,
`6310333648762c0d8f04c90a8b4b7fed6f3e59bc`; and the exact CFC/RTO
covariance construction recorded in those sources. They were read in
full. The actual original prior and current cap fields are independent
of the separately revealed observer.

At one calendar time, take any nonnegative features g_0,g_1 with
G=g_0+g_1<=1, including FBO's cutoff squares. For a kernel k set

    b_i=k*(g_i mu), p=b_0+b_1, r=b_1/p,
    ell(z,y)=g_0(z)r(y)^2+g_1(z)(1-r(y))^2,
    F(k)=int mu(dz)int k(y-z)ell(z,y)dy.                  (O1)

Use its ACTUAL old decision r for that kernel throughout. The two
source loss coefficients are bounded by one; in particular
`0<=ell<=G<=1`. The filtered source measure G mu has mass at most
one and is not substituted for the physical law in a source estimate.

Let `beta_s=sigma/2 in (0,1)` and define, for 0<x<=1/4,

    Psi(x)=x[1+log(C_*/x)]^beta_s, Psi(0)=0,              (O2)

with one sufficiently large fixed C_*. This function is increasing
and concave on the stated interval. Indeed if u=1+log(C_*/x),

    Psi'(x)=u^(beta_s-1)(u-beta_s)>0,
    Psi''(x)=-(beta_s/x)u^(beta_s-2)(u+1-beta_s)<0.        (O3)

All these risks lie in [0,1/4] because their kernel mass and filtered
source mass are at most one.

## 2. Conditional Gaussian-noise moment with the SAME old loss

For a realized positive phase Gaussian K_Gamma, let 0<k_N<=K_Gamma
and let N_z=Gamma^(-1/2)(y-z). Then

    I_N:=int mu(dz)int k_N(y-z)ell_N(z,y)
                                      (1+|N_z|)^sigma dy
                                      <=C Psi(F(k_N)).  (O4)

To prove it, use the positive reference measure on (z,y,i)

    dM=mu(dz)g_i(z)K_Gamma(y-z)dy.

Its mass is at most one, and
`int exp(c|N_z|^2)dM<=(1-2c)^(-d)` for 0<c<1/2 in phase
dimension 2d. The actual loss measure is M multiplied by

    omega_i(z,y)=[k_N(y-z)/K_Gamma(y-z)] d_i(r_N(y))^2,
    0<=omega_i<=1,

and its total mass is EXACTLY F(k_N). On normalizing that loss
measure, Jensen for the exponential gives conditional second moment
at most C log(C/F(k_N)). Since sigma/2<1, Jensen again bounds its
sigma moment by that power sigma/2. Multiplying by F(k_N) proves O4.
This uses no independence of the loss weight and the Gaussian noise.

The current Gaussian velocity score
`s_z=kappa^(-1)L_t^T Gamma^(-1)(y-z)` satisfies |s_z|<=|N_z|,
because its map from whitened noise has orthonormal rows. Thus O4
also prices an old-loss multiplier `(1+|s_z|)^sigma`.

There is a parallel two-slot version. The literal filtered posterior
pair has Gaussian noise exponential moments by its exact one-slot
marginals and Cauchy--Schwarz. Its ordered opposite-label packet has
mass F(k_N). Therefore its integral of
`(1+|N_0|+|N_1|)^sigma` is bounded by the same C Psi(F(k_N)).
Neither version assigns an actual history to a posterior pair.

## 3. Gaussian RTO averaging adds NO further logarithmic power

Write h=T-t and kappa_N^sigma=h^(-1)g_N^beta_s. Let
F_G(N)=F(K_(Gamma_N)). For the fixed nonnegative source populations
g_i mu, Gaussian data processing makes F_G INCREASING under every
future Poisson variance addition. By O3, Psi(F_G) is also increasing.
The inverse directional block g_N is DECREASING under the same
addition. Poisson association consequently gives

    E[g_N^beta_s Psi(F_G)]
       <=E[g_N^beta_s] E[Psi(F_G)]
       <=C Psi(E F_G).                                  (O5)

The second inequality is concavity, not an independence assertion.
Combining O4--O5 proves

    E[kappa_N^sigma I_N]
         <=(C/h) Fbar_G[1+log(C_*/Fbar_G)]^beta_s,        (O6)

for the Gaussian kernel. In particular the exponent remains exactly
sigma/2<1. Applying an indiscriminate Holder bound to the covariance
and loss weights would insert an unnecessary additional logarithmic
loss; O5 avoids it by the actual Poisson monotonicities.

## 4. The universal corrected and normalized kernels

For k_N=K_N exp(-gamma P_N), gamma fixed, PAT proves pathwise
`F(k_N)<=F_G` and the annealed relative comparison

    E F(k_N)>=c_gamma E F_G,
    c_gamma=E exp(-gamma B_N)>=exp(-C gamma)>0.          (O7)

This uses the scalar monotone envelope B_N of USP, not an unproved
monotonicity of the phase-dependent P_N. Equation O4 and monotonicity
of Psi allow I_N<=C Psi(F_G). Then O5 applies unchanged, and O7
converts its right side back to the actual corrected risk:

    E[kappa_N^sigma I_N]
          <=(C_gamma/h) Psi(E F(k_N)).                  (O8)

For this last conversion, concavity and Psi(0)=0 imply that Psi(x)/x
is decreasing; hence if y>=c_gamma x, then
`Psi(x)<=c_gamma^(-1)Psi(y)` on the risk range. No extension to a
larger, uncontrolled risk parameter is needed.

For the normalized kernel Kcal_N=k_N/m_N, the old decision is the
same as for k_N, and both its risk and its noise integral are divided
by m_N. Since m_N^(-1)<=exp(gamma B_N),

    E[g_N^beta_s I_(Kcal_N)]
       <=C E[g_N^beta_s exp(gamma B_N) Psi(F_G)]
       <=C E[g_N^beta_s exp(gamma B_N)] E[Psi(F_G)].      (O9)

The first factor is finite by EAM and fixed inverse covariance moments.
It is a DECREASING functional of N, so the second step is again the
valid opposite-monotonicity association. Also
`E F(Kcal_N)>=E F(k_N)>=c_gamma E F_G`. Thus O8 holds for the
normalized risk and its normalized loss measure as well, with a
different fixed constant. Its actual copy still needs its own exact
normalization calculation; O9 does not change that copy into a convolution.

The same reasoning allows an extra fixed factor g_N^p exp(lambda B_N),
p,lambda>=0, whenever that is the displayed observer multiplier: it
remains decreasing and has finite expectation. It does not authorize
an arbitrary multiplier involving increasing covariance statistics or
a mixed exponential such as exp(B_N g_N).

## 5. Conditional-component scope

O6--O9 average an old-loss Gaussian score/noise moment. They are useful
IF a proposed complete or partial physical estimate has already reduced
its negative contribution to that integral. They do not bound every
physical receiving product, and do not remove a signed or negative
covariance-copy contribution.

In particular the full positive polynomial tail of the physical
receiving term can be needed to pay the actual copy. Minimizing it
away in a physical-only scalar inequality and then citing O8 does
not prove a joint physical/copy estimate. The favorable adaptation
square is present in FBO, but its domination of the remaining terms
is not asserted here.

The established resource is precise: a genuine old-loss score bound
with power sigma averages under the actual RTO covariance with Osgood
power sigma/2, uniformly in the native height and classical stage.
The complete source/decision/copy comparison remains a separate gate.
