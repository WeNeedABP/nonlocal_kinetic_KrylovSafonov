# Exact evolving entropy balance for the one-sided anchor hinge

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Abbreviation: **HEB**, version 1.
Status: conditional target-sufficient d=1 native reduction; audit requested.
The reference-current premise HEB7 below is OPEN.

This note spells out the timewise condition needed after OAH. A bound
on only the complete integrated reference current by an entropy
occupation would NOT by itself give a contradiction. The required
estimate is timewise, or equivalently valid on every physical-time
subinterval with the same actual entropy and fine-face measure.

## 1. Exact accumulated entropy

Keep OAH v1's same actual sources B_I(ds,dz), cutoff e-ground futures,
pi(e)=e^2 chi(e)1_(e>0), source weight rho_e(v_s), and true anchors
s<T<B with weight B-T. Keep the same clipped bit vector b_I and common
reference harmonic vector h_delta. All integrals below are finite at
positive physical cutoff and clipping floor.

For a source (s,z,I), parameter e and anchor T, let

    D_(I,s,z,e,T)(r)
      =sum_i d(b_(I,i)|h_(delta,i)(r,X_r-(T-r)e,V_r+e)).

Define the total entropy of sources already born and anchors still
ahead of the current physical time by

    F_delta(r)=sum_I int_(s<=r) B_I(ds,dz) int pi(e)rho_e(v_s)
          int_(T=r)^B (B-T) E_(s,z)^(g_e,delta) D_(I,...,T)(r)
                      dT de.                       (HEB1)

The source interval is strictly contained in (0,B). Therefore
F_delta(0)=F_delta(B)=0. The first equality means no source has been
born yet; the second means no true anchor remains. Neither drops a
terminal value: the exiting diagonal T=r appears below.

Let S_delta(r)>=0 be the literal birth contribution to HEB1. It uses
the original ds-density of B_I and the same anchor/shear integral at
r=s. The common source-kernel argument gives

    int_0^B S_delta(r) dr >= c_eta>0,               (HEB2)

uniformly in delta and the native classical index. The lower bound
uses only a compact late-anchor subinterval and compact positive
shears; no native-error replacement is required for the constant bits.

The true terminal-face density is

    E_delta(r)=(B-r)sum_I int_(s<=r) B_I(ds,dz)
        int pi(e)rho_e(v_s) E^(g_e,delta)_(s,z)
          D_(I,s,z,e,T=r)(r) de >=0.                (HEB3)

OAH's full-tail domination and FCL's fixed-stage cutoff passage imply

    limsup_(delta->0) int_0^B E_delta(r) dr
                         <=C(1+L_eta)d.            (HEB4)

This is precisely the actual fine face at zero spatial offset.

## 2. The derivative identity

Let A_delta(r) be the accumulated ACTUAL-row pure-bit logarithmic
current at time r, with the same born-source and future-anchor
integrations as HEB1. Let R_delta(r) be the accumulated combined
reference contribution

    R_delta(r)=<int d_ref sum_i b_(I,i)
                       [h_(i,+)/h_i-1] nu(dw)>_r.

In OAH's notation R_delta is the time density of
J_beta+C_reference,beta. It is signed. At positive delta, the finite
rate product/Dynkin calculation and differentiation of the lower
anchor limit give the exact absolutely continuous identity

    F_delta'(r)=S_delta(r)+R_delta(r)
                            -A_delta(r)-E_delta(r). (HEB5)

Indeed the interior derivative is J_beta-C_beta
=J_beta+C_reference,beta-C_actual,beta. Differentiating the domain
T>r contributes minus the true diagonal HEB3. Differentiating the
source condition s<=r contributes the literal birth term. There are
no other moving boundaries.

OAH14 gives the same-weight, structural estimate

    A_delta(r)<=C_0 F_delta(r)                      (HEB6)

for almost every r, uniformly in physical cutoff and native index.

## 3. The exact remaining sufficient estimate

A sufficient new estimate is

    R_delta(r)>=-C_1 F_delta(r)-epsilon_delta(r),
    epsilon_delta>=0,
    limsup_(native limits) int_0^B epsilon_delta(r)dr=0,        (HEB7)

where C_1 is structural, and the error uses FCL's prescribed order:
remove physical cutoff at fixed native stage before the native
classical and sharp-family limits. A signed error whose negative
part has this vanishing L1 norm is equally sufficient.

Then HEB5--7 imply

    F_delta'+(C_0+C_1)F_delta
                           >=S_delta-E_delta-epsilon_delta.

Multiply by exp((C_0+C_1)r) and integrate from 0 to B. Both endpoint
entropies are zero, so

    int S_delta <= exp((C_0+C_1)B)
                           int (E_delta+epsilon_delta).       (HEB8)

The left side is at least c_eta. Fixing eta, HEB4 and the native
source budget d->0 contradict HEB8. Thus HEB7 would close this
d=1 native communication contradiction at the exact stated scope.
The inherited reduction from such communication to the d=1 target
would still need its complete assembly/audit before claiming a
target theorem; no all-dimensional conclusion is inferred.

An inequality merely saying
int R_delta>=-C int F_delta-o(1) for the COMPLETE window is weaker.
It yields c_eta<=C int F_delta+o(1), which is not a contradiction.
The timewise/subinterval requirement in HEB7 is essential.

## 4. What was gained and what is not supplied

The actual-row term, true-anchor boundary geometry and full shear
tails are now handled by OAH at d=1. The full remaining quantity is
the signed linear reference-harmonic term in HEB7. Its coefficient
is q(r,X_r-(T-r)e,V_r+e,w), evaluated at the actual sheared reference
sender. It is not constant in the auxiliary parameter and is not
source-receiver symmetric.

The elementary frozen coefficient family 1+epsilon cos(Ne) shows
why a uniform adjoint lower bound for an arbitrary such reference row
does not follow from bounded contrast and a smooth positive weight.
That observation alone is not an actual-harmonic or native-source
counterexample to HEB7. Its possible timewise cancellations remain
the concrete mathematical obligation.

## Version bindings and provenance

OAH v1: `native_one_sided_anchor_hinge_and_actual_logarithmic_current.md`,
blob `eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87`.
IAA v1: `native_integrated_anchor_adjoint_and_error_payment.md`,
blob `89292d6d6b0f5f1f0395f7b14387a8382c09e852`.
Inherited FCL, GSL, SLC, EGLP, GPC and HPC versions are those listed
in OAH. This is a direct finite-rate reconstruction of the evolving
source/anchor balance, not a new imported theorem. Independent audit
is requested; no formal verification or closure of HEB7 is claimed.
