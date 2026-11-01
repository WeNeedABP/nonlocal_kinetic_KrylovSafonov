# The Gaussian flux correction is exactly the moving-clock heat difference

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: exact same-prior identity; independent audit requested.
This reconstructs the Gaussian correction proposed by `/root` and
checks its full sign against PWT. It supplies a cancellation, not an
additional favorable dissipation or a strict entropy coefficient.

## GHC1. Physical, rational, and Gaussian relative fluxes

Fix a physical time s and the physical old/recent pair, independent of
the auxiliary future clock on (s,s+ell]. Retain any past label for which
this independence holds. Add the fixed rational velocity observation
U, a positive base spatial Gaussian, and the common centered future
Gaussian G with covariance

    Sigma=tau sum_j q_j L_(a_j,theta_j)L_(a_j,theta_j)^T,
    L_(a,theta)=(-a theta,theta), 0<a<ell.

The clock has deterministic intensity `da nu(dtheta,dq)`; nu is
independent of a. Initially it may be finite. Below it may also have
infinite small-q activity, provided q<=Q and `integral q nu<infinity`.
The physical prior pair is held fixed throughout the clock calculation.

Let m,n be the final observed pair, r=n/m, and

    F(m,n)=integral m psi(r), psi(r)=(1+r)log(1+r)-r,
    I_ab(m,n)=integral m (partial_a r)(partial_b r)/(1+r).

The notation I refers to coordinate or vector directions, not to a
conditional velocity law. Define rational and Gaussian noise fluxes

    j_R=n(E_new[U|Y]-E_old[U|Y]),
    j_G=n(E_new[G_v|Y]-E_old[G_v|Y]).

The relative physical velocity flux is `-(j_R+j_G)`, because the
observed velocity is the sum of physical velocity and these two noises.
Accordingly put

    P_R=-integral j_R.grad_x log(1+r),
    P_phys=-integral (j_R+j_G).grad_x log(1+r).

The Gaussian score identity gives

    j_G=-m[ Sigma_vx grad_x r+Sigma_vv grad_v r ].    (GHC1)

Thus, with all integrals referring to the SAME observed pair,

    P_R-P_phys
      =-Sigma_vx:I_xx-Sigma_vv:I_vx
      =tau sum_j q_j [a_j I_(x theta_j,x theta_j)
                                  -I_(x theta_j,v theta_j)]. (GHC2)

In particular Sigma_vx is negative for this clock convention. Its
spatial Fisher contribution in GHC2 is positive, and cannot be
discarded as if it were dissipation.

## GHC2. Differentiate one atom's observation direction

Let M denote the pair observed with the REST of the clock, plus the
same rational and base spatial observations. For fixed theta,q define

    H_a(M;q,theta)=F(M)
                 -F(G_(tau q L_a L_a^T) M),
    L_a=(-a theta,theta), 0<=a<=ell.

Here the rest pair M is held fixed while a varies. The covariance
derivative version of the relative de Bruijn identity is

    dF(G_(C(a))M)/da=-(1/2) C'(a):I(G_(C(a))M).

It holds for the perspective psi entropy, with the I defined in GHC1.
The direction derivative is `L_a'=(-theta,0)`, so

    dH_a/da
       =tau q [a I_(x theta,x theta)-I_(x theta,v theta)]
                               evaluated at G_(tau q L_aL_a^T)M. (GHC3)

The covariance derivative is not positive semidefinite, and H_a need
not be increasing in a. The exact signed identity GHC3 is used.

## GHC3. Campbell gives the whole heat-loss difference

Apply the Poisson Mecke formula to the sum in GHC2. Upon removing the
summed atom, its rest clock has the original clock law; adding the
atom back gives exactly the pair appearing on the right of GHC3.
Since the physical prior does not change with that added future atom,

    E_clock(P_R-P_phys)
       =integral nu(dtheta,dq) integral_0^ell da
                                         E_rest[dH_a/da]
       =integral nu(dtheta,dq)
                          E_rest[H_ell(M;q,theta)-H_0(M;q,theta)].

PWT's terminal tilted and current vertical losses are precisely

    L_tilt=integral E_rest H_ell nu,
    L_v=integral E_rest H_0 nu.

Therefore

    E_clock P_R=E_clock P_phys+L_tilt-L_v.           (GHC4)

There is no factor less than one and no unaccounted endpoint atom.
The a=0 term is the vertical heat loss, not zero. The upper endpoint
is the oblique terminal heat loss with the same rest-clock law.

For a finite clock and fixed positive base spatial covariance the
calculations are ordinary smooth finite-measure identities. They also
hold for the bounded-upper-q infinite clock. To justify this directly,
retain the physical ratio cap n<=K m with K finite. The base spatial
Gaussian and GRF give a uniform bound on I_xx, independent of the
future covariance, in terms of its inverse base covariance, K, M,N.
Rational score bounds give `trace I_vv<=C_R N`; Cauchy--Schwarz pays
I_xv. Consequently the absolute value of GHC3 is at most a constant
times q(1+a), uniformly in the rest clock. Its integral is finite
because `integral q nu<infinity` and ell is finite. The signed Mecke
formula, differentiation, and fundamental theorem in a are therefore
legitimate by absolute integrability. The same bounds make both
individual stable heat-loss integrals finite. This argument retains
positive base spatial blur; it does not assert a new uniform limit
as that blur vanishes.

## GHC4. Reconcile the exact two-time balance

PWT's physical-weight identity along fixed lag is

    E P_R=d_s Fbar-C_state+D_death/h-B_source/h
                                      -O_source+L_tilt-L_v.

Substituting GHC4 cancels the complete heat difference and gives

    E P_phys=d_s Fbar-C_state+D_death/h-B_source/h-O_source. (GHC5)

This is exactly the ordinary entropy balance for a common observation
whose distribution is fixed along a constant-lag diagonal. It explains
why estimating the Gaussian correction and the two heat losses as
separate favorable terms would count the same quantity twice.

LTC controls the physical relative flux under its paid velocity moments;
RFE/SMC and subsequent Gaussian-score estimates give quantitative
positive-lag current bounds. GHC does not transfer those bounds to
zero lag. Nor does it alter the coefficient-one death term. Additional
information from actual source chronology is still required for the
strict physical-diagonal entropy gate.

The independence premise is material. For terminal Doob-weighted
pairs whose physical prior changes when a future atom is inserted,
GHC3 alone is not the Mecke integrand: the corresponding prior-response
term must also be included and paid. GHC4 is exact for PWT's physical
weights and independent future observation clock, not automatically
for those different labeled constructions.
