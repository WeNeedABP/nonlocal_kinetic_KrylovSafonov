# Two mixed-density obstructions in the critical calibrated class

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: explicit operator countertests, not a counterexample to spatial
occupation regularity. They identify a gap in one possible critical
renewal argument after CMS.

At critical mark calibration one assumes

    |n| |w|^(1+sigma)<=C,       |m| |w|<=C.

The CMS positive exit power vanishes at this scaling. A fixed-time
spatial Fourier bound is false for time-dependent focal packets, so an
occupation estimate must retain time. For autonomous packets one may
instead try to propagate a velocity-frequency density through the
baseline waiting time and the accepted mark. The two natural mixed
norms do not provide a common uniform propagation estimate.

## CDN1. Integrating conditional velocity envelopes loses the mark bound

For a joint frequency measure write formally

    ||rho||_(M_Xi L-infinity_Eta,w)
      =integral esssup_eta |rho(xi,eta)|/w_Z(eta) dxi,
    w_Z(eta)=(1+|eta|/Z)^(-gamma).

The spatial variable may instead be an atomic measure. Fix `Z=1`, a
geometric ladder `A_j=B^j`, and disjoint mark bands
`w in [c_1/A_j,c_2/A_j]`, together with their reflections. On the
`j`th band put symmetric Fourier atoms at

    (n,m)=+(A_j^(1+sigma),A_j),
    (n,m)=-(A_j^(1+sigma),A_j),

with a fixed positive fraction of the allowed mass. These are one
actual mark-dependent row with both critical calibrations. Take input

    rho(dxi,deta)=delta_0(dxi) w_1(eta)1_[1,4A_J](eta)deta.

Its displayed mixed norm is one, and it is a finite measure. For each
`j<=J`, restrict the positive branch to incoming `eta` in a fixed
interval comparable to `A_j`. The normalized mark kernel

    B_eta(dn,dm)
      =[a0 c_sigma |eta|^sigma]^(-1)
        integral (1-cos(eta w))mu_w(dn,dm)nu(dw)

has mass bounded below by a positive constant times `q` on this branch:
the mark band has stable mass comparable to `A_j^sigma`, the denominator
has the same order, and a fixed subinterval avoids cosine zeros.

Its landing spatial atom is `Xi=A_j^(1+sigma)`, distinct for every `j`.
At landing velocities comparable to `2A_j`, the input and output
weights have a uniformly comparable ratio. Each spatial atom therefore
contributes at least `c q` to the output mixed norm. The total output
norm is at least `c q J`.

Thus the normalized accepted mark operator is unbounded on this mixed
norm, for every fixed `gamma>0`. The defect persists for finite packet
truncations and finite input measures, so it is not an infinite-mass
technicality. Dividing the input by its mass gives the same ratio of
operator norms for probability inputs.

The decaying velocity weight can control a column at one fixed output
velocity after integrating all marks. It cannot be moved through an
integral of conditional spatial envelopes: different marks put the
large columns at different spatial atoms and different velocities.

## CDN2. Integrating spatial mass first loses the free-flight bound

Consider the opposite norm

    ||rho||_(L-infinity_Eta,w M_Xi)
      =esssup_eta [integral rho(dxi,deta)/deta]/w_Z(eta).

Even the next baseline waiting-time operator is unbounded on this norm
for arbitrary correlated joint inputs. This has nothing to do with
rough marks or large frequencies.

In dimension one let `lambda(v)=a0 c_sigma |v|^sigma`, and put
`lambda_1=lambda(1)>0`. Fix a small `delta<1/4`. For
`0<epsilon<delta`, define the joint input measure by

    eta=1-r,       xi=lambda_1 r,
    epsilon<r<delta,       input mass dr.

Its velocity marginal density is one on `(1-delta,1-epsilon)`, and
its weighted reverse mixed norm is bounded independently of `epsilon`.
All its spatial and velocity frequencies lie in a fixed bounded set.

For `xi>0`, the density at velocity `z>eta` of the next baseline event
along the free flight is

    K_xi(eta,z)
      =lambda(z)/xi * exp[-xi^(-1) integral_eta^z lambda(v)dv].

At `z=1`, the specified correlated input gives

    K_(lambda_1 r)(1-r,1)
      =r^(-1) exp[-(lambda_1 r)^(-1)
                                integral_(1-r)^1 lambda(v)dv]
      >=c/r.

Consequently the output velocity density at `1` is at least
`c log(delta/epsilon)`. For each fixed `epsilon` this density is
continuous near `1`, so the essential supremum has the same lower bound.
The output weight near `1` is a fixed harmless constant. Thus the
operator norm diverges as `epsilon` decreases to zero.

This example remains valid with a fixed physical-time horizon:
the time needed to travel from `1-r` to `1` is exactly `1/lambda_1`.
Taking the horizon greater than `2/lambda_1` retains the displayed
contribution, as well as a neighborhood needed for the essential
supremum. Appending an independent accepted probability merely
multiplies the example by that probability.

For each individually fixed `xi`, the free-flight column integral
can be bounded uniformly. CDN2 explains why that bound does not allow
one to integrate over `xi` after replacing a correlated joint input by
only its velocity marginal envelope. The choice of spatial slope can
focus different incoming velocities into the same output velocity.

## CDN3. Exact scope

Neither test proves that these correlated inputs occur with enough
mass from the specific terminal state `(xi,0)` in an actual critical
packet process. Producing them may itself have a compensating cost.
Thus these are obstructions to an abstract one-step mixed-norm
contraction, not counterexamples to the desired occupation estimate.
Any successful renewal argument must retain additional correlation,
waiting-time, or mark-history information rather than switching between
the two mixed norms at no cost.
