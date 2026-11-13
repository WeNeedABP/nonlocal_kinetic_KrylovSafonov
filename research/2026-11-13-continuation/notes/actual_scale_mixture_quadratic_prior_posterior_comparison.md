# An actual scale mixture has quadratic prior and posterior comparison

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: QSM. Version 1, frozen candidate; independent audit requested.
Scope: a precise statistical consequence of MCS's joint actual marking.
No physical-current comparison or communication theorem is asserted.

## QSM1. One law, overlapping sources, and an unrevealed mixture

Use MCS v1 97c7fe17997ca77370752b28ca7d6184cc2b39a2 and exactly its
unchanged natural baseline, observed first source S, immutable I, full
constant Poisson core, overlapping thinnings, and seeded actual weights

    L_z(c),      A_Z(c)=int_0^Z L_z(c)dz.

For Z>=1 define

    rho_Z(c)=A_Z(c)/Z,
    nu_bar_Z(c)=rho_Z(c) mu_c.                            (QSM1)

The scale in this definition is UNREVEALED. Equivalently choose a uniform
z in [0,Z], use its actual recent source population, then forget z.
Each individual source has l_z=exp(-z/sigma), h_z=exp(-z), and
kappa_z h_z=c_*. All descendants, companion marks and physical tails
remain unchanged. MCS's markings overlap; their intensities are not
summed into a different physical generator.

The density rho_Z is a density on the actual marked path prefix at c.
Since E[L_z(c)|first-source data]=1, it preserves the initial/source
and color masses. Its projection to phase or copied observation is
the corresponding weighted law. These are marginal population
statements at c, not a claim that rho_Z(c) is a density martingale
defining one new conservative path law at every c simultaneously.

## QSM2. The exact Poisson second cumulant

MCS writes A_Z as a deterministic seed plus a Poisson integral of W_Z.
The independent Poisson-increment formula gives exactly

    Var A_Z(c)
       =int_0^c int k0(w)dw int_0^1 W_Z(a,w,u)^2 du da.

MCS11 gives W_Z<=C log(1/u). For a fixed sufficiently small epsilon>0,

    W_Z^2<=C_epsilon W_Z u^(-epsilon).

The same calculation as MCS12, using epsilon<d/(d+sigma), therefore
gives the full-tail bound

    Var A_Z(c)<=C Z.                                     (QSM2)

It is uniform in c and conditional on the first-source data. Also
E A_Z(c)=Z, exactly, including the seed. Thus

    E(rho_Z(c)-1)^2<=C/Z.                                (QSM3)

In particular the chi-squared divergence of the weighted full-prefix
law from the ordinary full-prefix law is <=C/Z. Projection and addition
of independent copied noise preserve or reduce that divergence.
Consequently, for phase, tag/source, or copied observation projections,

    TV(nu_bar_Z,mu)<=C/sqrt(Z),
    Hellinger_squared(nu_bar_Z,mu)<=C/Z,
    relative_entropy(nu_bar_Z | mu)<=C/Z.                (QSM4)

Here Hellinger_squared is int(sqrt(dnu)-sqrt(dmu))^2.
For the entropy bound use log rho<=rho-1 and E rho=1.
No reverse chi-squared bound is asserted.

This concentration is obtained by averaging DIFFERENT stable-scale
channels with kappa_z h_z fixed. It does not contradict the earlier
fixed-channel log-age weight obstruction. The limit in QSM4 is the
ORDINARY population mu, not an instantaneous product-source prior.

If z is instead revealed, the full joint law of (z,path) has density
L_z relative to uniform-z times mu. QSM3 need not hold for that
revealed joint law. Forgetting z is essential to this statistical
comparison.

## QSM3. A bounded-field posterior refit lemma

Let P and Q be probability laws on one latent space, let G be the SAME
measurable field in [0,1], and observe the SAME measurable O. Denote

    u_P(O)=E_P[G|O],       u_Q(O)=E_Q[G|O].

There is a universal constant C such that

    E_P|u_P-u_Q|^2+E_Q|u_P-u_Q|^2
                                  <=C Hellinger_squared(P,Q). (QSM5)

For completeness, disintegrate the laws over O, with output densities
p,q and conditional laws P_y,Q_y. If h_y^2 is their squared Hellinger
distance, boundedness of G and the TV/Hellinger inequality give
|u_P(y)-u_Q(y)|^2<=h_y^2. The full squared Hellinger distance is

    int [(sqrt p-sqrt q)^2+sqrt(pq) h_y^2]dy.

Since h_y^2<=2 and

    p<=2sqrt(pq)+2(sqrt p-sqrt q)^2,

the p-weighted posterior difference is at most a universal multiple
of this full distance; the q-weighted bound is identical. On an output
null set for one law, bounded posterior extensions cost at most the
other law's mass, already present in the first square. This proves QSM5.

Apply QSM5 on the common full-prefix space, augmented by the SAME
independent ballistic copy, to QSM3. For any fixed bounded common G
(in particular I, the SAME U, or the SAME F),

    E_mu|u_bar_Z-u_mu|^2
       +E_nu_bar_Z|u_bar_Z-u_mu|^2<=C/Z.                  (QSM6)

The expectation on each side has its actual prior. No receiving prior
is silently relabeled. The conditional means can include the observed
original S. The copy parameter may depend on Z; QSM6 is valid for
each such common observation.

QSM6 is a quadratic posterior comparison. A retained physical current
still contains row/mark derivatives or increments and its exact
weights. Neither a current cost C/(tau Z) nor absorption into the
physical square follows from QSM6 alone.

## QSM4. The moving-mixture fine face also stays bounded

Now set tau=exp(-Z), let the physical age be c=L-tau, and use the
unrevealed mixture QSM1 at this age. The ordinary decoder error is

    D(c)=|theta_alpha(S+c,X_(S+c))-I|.

MCS retains the original spatial modulus and ordinary native estimate

    E int D(c)dc<=C(alpha+e_j)

on one fixed physical strip. Its pathwise envelope is

    A_Z(c)<=K Z+R_c,       sup_c E R_c^2<=C.               (QSM7)

The same separated-level classifier as MCS yields a bad-level term
rho_Z(c) 1_(D(c)>b0 alpha Z). Put T_c=D(c)/(b0 alpha).
For Z0>=1, pathwise,

    int_(Z0)^(Zmax) rho_Z(c) 1_(Z<T_c) dZ
       <=K T_c+R_c log(1+T_c).                            (QSM8)

The random threshold can be correlated arbitrarily with R_c.
Cauchy--Schwarz on the joint physical-time/probability measure and
log^2(1+t)<=C t for t>=0 give

    E int R_c log(1+T_c)dc
       <=[E int R_c^2 dc]^(1/2)
          [E int log^2(1+T_c)dc]^(1/2)
       <=C [alpha^(-1)E int D(c)dc]^(1/2).                (QSM9)

Thus the integrated bad-level term is bounded after the fixed-alpha
classical/exit passage. QSM3 supplies a uniform second moment of rho_Z;
the natural velocity moment and independent TBC-copy calculation in
MCS7 give the same exponentially summable displacement term.

Consequently, for Zmax<=c_f/alpha,

    int_(Z0)^(Zmax) int_(L0)^(2L0)
       Risk(I | S,O_(L,Z); nu_bar_Z) dL dZ<=C.             (QSM10)

Revealing the uniform inner scale z gives extra information, hence its
average conditional risk is at most the risk in QSM10. Therefore the
fine budget holds for that revealed-scale variant as well, even though
its full joint prior does not satisfy QSM3.

At c=0 all L_z(0)=1. The genuine product-born coarse population is
therefore unchanged in either variant.

## QSM5. Same Bellman field and remaining current obligations

LCT v1 78fe9efaf48416da618348d26535321e1beffd5a gives pointwise

    E L_z(c)(|F-I|+|U-I|)<=C d_j

before reward, uniformly in z. Averaging proves the same bound with
rho_Z. Thus the integrated difference between the true F/U conditional
variance and immutable Brier risk is <=C d_j Zmax. It is bounded for
Zmax<=c_f/alpha and vanishes if alpha Zmax->0 after the native passage.

QSM provides a self-averaging actual source population, a quadratic
common-field posterior comparison to ordinary mu, and its moving
fine budget. It does not make ordinary mu an instantaneous product
population, and it does not propagate product scores to descendants.

A current for the moving mixture must retain its scale-boundary and
normalization derivatives, every fixed-scale birth/death contribution,
and the full physical negative square. The positive source-current
part has not been estimated by QSM. The precise next possible use is
to test the C/Z posterior refit within a SAME-weight signed-current
identity; a linear current estimate from TV alone remains only
of order 1/sqrt(Z).
