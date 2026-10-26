# Sharp physical-time energy and source cost of the periodic coding family

Date: 2026-10-26. Author:
`/root/clock_hessian/general_prior_passive`.
Status: auxiliary theorem with complete proof below; independent audit
requested. This gives actual physical-time information for the exact
multiscale family, not a target counterexample or a general signed-current
estimate for all solutions.

Inputs read: PMS `periodic_multiscale_signed_passive_obstruction_20261026b.md`
(4d94a4a2f1ec40cecd62c046b9c170425386baba), FHP
`many_scale_full_horizon_passive_obstruction_20261026b.md`
(653720384456ed3692ba3bc63b8c25e5154eb595), and FSH
`full_stable_early_hessian_obstruction_20261026b.md`
(b46c8173b6f232198efc3c81473b57b946ecec86). The complete target was read
from `launch_message.txt`; its hypotheses are not changed.

## ATC1. Smooth colors that retain the frozen signed obstruction

Use PMS's dyadic integer L=2^m>=64, frequencies M_n=L^n, stopped
martingale color and independent finest square-wave sign

    f_(N,L)(y)=1/2+L_N(y)+epsilon H(y),
    H(y)=b(M_H y),  M_H=M_(N+1)=L^(N+1),  epsilon=1/8.

The low part L_N is constant on each grid cell of length 1/(2M_N).
Let eta be a fixed nonnegative even smooth probability mollifier supported
in [-1,1], fix theta=1/64, and put

    rho=theta/M_H,
    g_(N,L)=eta_rho*f_(N,L),
    eta_rho(y)=rho^(-1)eta(y/rho),                          (ATC1.1)

with periodic convolution. Then g is smooth, periodic and [0,1]-valued.
The constants in its derivative bounds

    ||g'||_infinity<=C M_H,
    ||g''||_infinity<=C M_H^2                             (ATC1.2)

depend on eta,theta but not on N,L.

This smoothing does not remove PMS's frozen positive mechanism. Indeed
write b_theta=eta_theta*b on the period-one circle. The fine component
of g is epsilon b_theta(M_H y), while its original coefficient still
uses H=b(M_H y). The profile differs from b only within theta of the
two square-wave boundaries, a set of measure at most 4theta, so

    r_theta:=integral_0^1 b(y)b_theta(y)dy>=1-8theta>0.     (ATC1.3)

Both b and b_theta change sign under y->y+1/2. Thus the conditional mean
of b_theta given b=+1 is r_theta, and given b=-1 is -r_theta.
The low-part convolution differs from L_N only within rho of the
2M_N grid boundaries, of total measure at most 4M_N rho=4theta/L.
Its L1 error therefore tends to zero as L tends to infinity, uniformly
in the bounded low color.

In PMS4's fixed-N scale limit, the full fine phase M_H y mod 1
homogenizes uniformly just as its binary sign does. Averaging the smoothed
fine color conditional on the coefficient's sign H replaces epsilon by
epsilon r_theta. The low-part smoothing error vanishes; Gaussian
convolution and bounded first-variation expectations justify that passage
as in PMS4. Consequently the smoothed family, with the SAME coefficient
maps, still has positive selected-band contribution c sqrt(N)-C after
L is chosen sufficiently large. PBR's exact baseline identity applies to
the smooth g too, so the entire signed periodic budget retains that lower
bound. This note therefore studies smooth versions of the actual frozen
obstruction, rather than a separate high-frequency test function.

## ATC2. A pointwise lower bound for the original spatial jump energy

Let Gamma_sigma(g)(z)=integral_R |g(z+u)-g(z)|^2|u|^(-1-sigma)du,
where 0<sigma=2alpha<2. There are constants 0<c<C, independent of N,L,
such that for EVERY z in R,

    c M_H^sigma<=Gamma_sigma(g)(z)<=C M_H^sigma.           (ATC2.1)

Upper bound: (ATC1.2) and 0<=g<=1 give
|g(z+u)-g(z)|<=min(1,C M_H|u|). Split the integral at |u|=M_H^(-1).
Both resulting integrals are C M_H^sigma because 0<sigma<2.

Lower bound: choose a low-color grid cell of length
ell=1/(2M_N)=L/(2M_H) containing z; at a boundary either neighboring
cell may be chosen. At least one direction from z remains inside that
cell for a distance ell/2>=16/M_H. In that direction take a subinterval
at distances between 1/M_H and 5/M_H from z. It lies inside the same
low-color cell, away from that cell's endpoints by more than rho wherever
we use it. It contains at least three complete fine periods and hence a fine-high
plateau and a fine-low plateau, each containing an interval of length
at least 1/(8M_H), all of whose points have distance more than rho from
both fine-square-wave boundaries and the low-color cell boundary.

On those two intervals, convolution leaves the exact values C_0+epsilon
and C_0-epsilon respectively, where C_0 is the fixed low color of the
chosen cell. Their difference is 2epsilon. For any base value g(z), at
least one interval therefore has |g(z+u)-g(z)|>=epsilon. Its length is
at least 1/(8M_H) and |u|<=5/M_H, whence its contribution is at least

    epsilon^2 (8M_H)^(-1)(5/M_H)^(-1-sigma)
                                          =c M_H^sigma.

The argument does not assume that z lies away from a color boundary.
It gives a uniform pointwise lower bound, not merely an averaged Fourier
estimate. The fixed hidden color amplitude is essential here.

## ATC3. A classical transported observable and its exact energy scale

Let K(r,y,v,v+w) be ANY increment-even kernel on the whole phase space
with fixed two-sided bounds lambda|w|^(-1-sigma) and
Lambda|w|^(-1-sigma). In particular it may be the original PMS kernel
or its canonical representation; the kernel itself is unchanged by that
representation choice. Define on 0<=r<=T

    F(r,y,v)=g(y-rv).                                    (ATC3.1)

It is smooth, bounded and its free-transport derivative is zero. Setting
h=-L_K F therefore makes it an exact classical solution of

    partial_r F+v partial_y F=L_K F+h.

The principal value exists by smoothness and increment evenness. Changing
variables u=rw in the ORIGINAL collision energy and using ellipticity,
then (ATC2.1), gives for every state and every r>0

    c (r M_H)^sigma
       <=Gamma_K(F)(r,y,v)
       :=integral |F(r,y,v+w)-F(r,y,v)|^2 K(r,y,v,v+w)dw
       <=C (r M_H)^sigma.                               (ATC3.2)

At r=0 all terms vanish. This comparison is uniform over the kernel and
prestate. It uses the original jump kernel and every jump size; no clock
annulus has been removed and no replacement energy is being introduced.

Let Z_r be ANY actual law with this kernel for which the original stopped
occupation is defined, and let 0<=tau<=T be its stopping time. No special
spatial or velocity distribution is required. Integrating the pointwise
bounds yields the sharp two-sided duration relation

    c M_H^sigma E[tau^(1+sigma)]
        <= E_original:=E integral_0^tau Gamma_K(F)(r,Z_r)dr
        <=C M_H^sigma E[tau^(1+sigma)].                  (ATC3.3)

The factor 1/(1+sigma) is absorbed in c,C. Jensen consequently gives

    E tau<=C M_H^(-sigma/(1+sigma))
                         E_original^(1/(1+sigma)).       (ATC3.4)

For a deterministic unstopped duration T the energy is comparable to
M_H^sigma T^(1+sigma), independently of the actual law. Thus the natural
order-one-energy lifetime of this hidden high-frequency color is exactly
M_H^(-sigma/(1+sigma)). A stopping rule cannot evade the relation between
mean surviving duration and original energy.

This assertion applies to every actual full-clock law when one is used;
it is not an existence theorem for a new rough-coefficient stochastic
model. The pointwise classical observable and the energy inequalities do
not require such a construction. They also apply to stopped laws supplied
by the repository's existing process framework.

## ATC4. The source cost is also sharp, with no cancellation assumption

Evenness and the centered second-difference formula, together with
(ATC1.2), give the global upper bound

    ||h||_(L-infinity([0,T] x R x R))<=C (T M_H)^sigma.    (ATC4.1)

To obtain a lower bound despite possible state dependence of K, choose
a low-color cell on which L_N attains its maximum. It contains many fine
periods since L>=64. On a fine-high plateau away from both kinds of
boundary, g equals the GLOBAL maximum of the unsmoothed color and hence
of g. A nearby fine-low plateau in the same low cell is lower by
2epsilon and has length at least 1/(8M_H), at distance at most 5/M_H.
At a maximum z_* all other increments of g are nonpositive. Therefore
there is no positive tail contribution that can cancel this local loss.
For EVERY z_* in a fixed interior subinterval of the fine-high maximum
plateau, ellipticity and a neighboring low plateau give, at any state
with y-rv=z_*,

    -L_K F(r,y,v)>=c (r M_H)^sigma.                       (ATC4.2)

Periodicity permits taking that maximum-plateau subinterval inside
(-1,1), with positive distance from its endpoints. Choose v in a small
interval around zero and y so that y-rv stays in that subinterval.
For r in a nontrivial interval near T these states form a set of positive
Lebesgue measure within the target's spatial and velocity interior. The
lower bound therefore applies to the ESSENTIAL supremum, even though K
is merely measurable. Together with the upper bound it proves

    c (T M_H)^sigma<=||h||_infinity<=C (T M_H)^sigma.      (ATC4.3)

A uniform source bound therefore forces T<=C/M_H (up to the source bound
to the power 1/sigma). This is even shorter than the order-one-energy
lifetime. The conclusion is about this transported observable; it is not
a universal lower source bound for arbitrary solutions with similar data.

## ATC5. Pay the actual selected coding bands with the original energy

At physical time r let P_r be the actual alive prior, with its attached
true prestate color F(r,.) and the actual current maps. For a subprobability
alive prior, use homogeneity of the perspective/first variation; its
normalized prior is multiplied by the survival probability. FHP1's
prior-uniform estimate yields, for ANY probability prior and any such
bounded color,

    E_copy integral_0^infinity dh integral da/a |T_q(P_r,F)|
                                                    <=C q^alpha.

For PMS's N selected intervals Q_N=union_[n=1,N][q_n,2q_n],

    integral_(Q_N) q^alpha nu(dq)=c_alpha N log 2.

The actual stopped full-h ABSOLUTE first-variation budget on these bands
therefore obeys

    J_coding:=integral_0^T dr E_copy integral_0^infinity dh
                   integral_(Q_N)nu(dq) integral da/a |T_q(P_r,F)|
       <=C N E tau
       <=C N M_H^(-sigma/(1+sigma))
                                E_original^(1/(1+sigma)).              (ATC5.1)

All actual jump sizes remain in Gamma_K and in the process. Q_N restricts
only which passive-current contributions are being measured. The bound
also holds for the sum of positive parts or any signed subintegral there.
Since M_H=L^(N+1) and L>=64, the coefficient
N M_H^(-sigma/(1+sigma)) tends to zero exponentially in N and is uniformly
bounded. In particular this family satisfies a uniform energy payment
J_coding<=C E_original^(1/(1+sigma)), despite its arbitrarily large
instantaneous frozen current.

## ATC6. What has and has not been resolved

The same smooth bounded colors can have a frozen signed current of size
sqrt(N), but their finest hidden component imposes a sharp physical-time
energy cost. Under the transport-preserving realization F=g(y-rv), the
original energy and source prevent that frozen gain from persisting for
a uniform positive duration. This is a quantitative family-specific
obstruction to converting the frozen construction into a PDE example.

The estimate does not bound the full all-q passive current along an
arbitrary evolving prior, does not pay local exits, and does not show that
a true homogeneous solution with h=0 must have the particular transported
form (ATC3.1). An improved realization might evolve the color through the
actual PDE or exploit signed cancellations in its source. Such a route
must overcome the pointwise original-energy cost for this explicit
transported family; the target Holder problem remains open.
