# Fine endpoints of the unnormalized scale-mixture difference

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: UFE. Version 1, compact addendum to USL; independent audit requested.

Exact inputs:
- QSM v1 50a030406fc80379be6cd7842c950f0928539442;
- USL v1 25f466de084627b10a7087f61869d71e3cbd862d;
- LFB v2 c70dd6a3dca90da8b3718f11048982872a779bbe;
- MCS v1 97c7fe17997ca77370752b28ca7d6184cc2b39a2.

No source sign or physical-current bound is asserted.

## 1. Exact same-field Bayes-risk difference

At fixed physical age c and Z>=1, let nu_bar_Z=rho_Z mu with
rho_Z=A_Z/Z as in QSM. The copy observation is the SAME under the
two priors, including the original observed S. Let G in [0,1] be
one common field, u_mu=E_mu[G|O,S], and u_bar=E_nu_bar[G|O,S].
Denote their true conditional-variance risks by V_mu and V_bar.

Conditional least squares gives exactly

    V_bar-V_mu
      =E_mu[(rho_Z-1)(G-u_mu)^2]
                       -E_nu_bar|u_bar-u_mu|^2.          (UFE1)

QSM's full-prefix chi-squared bound and |G-u_mu|<=1 imply

    V_bar-V_mu<=C sqrt(V_mu/Z).                          (UFE2)

Also V_bar>=0 gives V_bar-V_mu>=-V_mu. Consequently

    |V_bar-V_mu|<=V_mu+C sqrt(V_mu/Z).                   (UFE3)

The favorable negative refit in UFE1 is kept until this argument.
There is no separate C/Z additive term in UFE3.

All expectations keep their actual priors. The proof is valid for
immutable I, SAME harmonic U, or SAME Bellman F. If a finite cohort
has mass below one, the homogeneous version follows with its fixed
mass included in the harmless constant.

## 2. Coefficient-one fine-floor averaging

Use the observation diagonal c=L-exp(-Z), and integrate L on the
fixed horizon interval. Write

    B_mu(Z)=int V_(mu,L)(Z)dL,
    B_bar(Z)=int V_(bar,L)(Z)dL.

Suppose the ordinary same-field fine budget holds:

    int_(Z0)^(c_f/alpha) B_mu(Z)dZ<=C.                  (UFE4)

For I this is the original LFB budget. For the SAME F or U the
ordinary linear near-bit estimate transfers it on that finite
range, with the classical/smoothing errors removed at fixed alpha.

Choose Z_-(alpha)<Z_+(alpha)<=c_f/alpha, with

    D_alpha=log(Z_+/Z_-)->infinity.

UFE3 and Cauchy--Schwarz over the fixed horizon interval give

    Z int |V_(bar,L)-V_(mu,L)|dL
          <=Z B_mu(Z)+C sqrt(Z B_mu(Z)).

Average with the probability measure dZ/(D_alpha Z).
The first term has mean <=C/D_alpha by UFE4. Jensen bounds the
second term by C/sqrt(D_alpha). Therefore

    (1/D_alpha) int_(Z_-)^(Z_+)
       [Z int |V_(bar,L)-V_(mu,L)|dL] dZ/Z
                                     <=C/sqrt(D_alpha). (UFE5)

Thus the UNNORMALIZED risk difference Z(V_bar-V_mu) vanishes at
the same logarithmically averaged fine endpoints used by the
coefficient-one interface. The bound also holds after restricting
the horizons to one common good-clock set, since the left side is
nonnegative and the whole-strip fine budget controls it.

At the genuine initial coarse face c=0, every seeded L_z(0)=1.
Hence rho_Z(0)=1 and

    V_bar(0)=V_mu(0)                                    (UFE6)

exactly, for every admitted coarse parameter. No propagated
product-law assertion is needed.

## 3. What this permits in the exact current

On a fixed positive floor, define the signed difference potential

    P_L(tau)=Z(tau)[V_(bar,L)(tau)-V_(mu,L)(tau)].

The complete distributional derivative of P_L includes the difference
of the physical mean/square currents, the full USL source, and all
moving normalization/boundary terms. If those exact terms are kept
together and integrated without another changing weight, the result
is simply the endpoint difference. UFE5--6 pay those endpoints after
the indicated fine-floor/horizon averaging.

This observation does not pay an individual positive source term.
In particular it does not bound USL's rate-weighted R_Z by the
unweighted prior comparison, remove the new stable entropy debit,
or justify dropping the exact commutator. Additional nonconstant
clock weights introduce their own pairing with P_L and require
a separate estimate.

UFE therefore supplies a precise endpoint option for a future
signed-potential argument. Statistical equivalence of the mixture
and ordinary population has not itself produced communication.
