# One genuine copy band can have small heat and retain both covariance floors

Date: 3 November 2026. Author: `/root/communication`.
Status: exact band-selection corollary of the saved same-population
trace, heat and stopped-posterior statements. The physical-current
coercivity needed to close the target is not proved. Abbreviation: EBC.

This answers the simultaneous-selection question precisely. It is
possible to select one logarithmic band with small genuine copy heat
while retaining the stopped covariance floors on most of EACH color's
weighted output mass. This does not make those two output sets overlap,
does not bound an inverse observed density, and does not supply a
lower bound for color/velocity information work.

## EBC1. One actual population and all the compatible inherited inputs

Use a genuinely stopped sharp-family population from BAT/RVC, with
bounded alive velocity |V|<=R_* and the unchanged underlying original
future. Fix a physical buffer [t_*,T]. Weight it by
w(V)=(1+|V|^2)^(-1), as in RDP/SMP. A coherent positive BCM mixture
may also be used with parameter eta; the same stop and true sources
must then be retained. The ordinary case is eta=0.

At each physical time this gives one finite positive law mu_t on
(I,X,V), I in {0,1}. All observations below are independent spatial
stable convolutions of this SAME law. Let their widths be

    ell_j=ell_base theta^j,
    theta=2^(-1/sigma),
    s_j=log(1/ell_j)=s_base+j log(1/theta).               (EBC1)

Write p_ij for color densities, p_j=p_0j+p_1j, b_j=p_1j/p_j and

    R_j=integral_(t_*)^T integral p_j b_j(1-b_j) dy dt.

The color masses

    M_i=integral_(t_*)^T integral p_ij dy dt

do not depend on j. Assume M_i>=m_*>0, as holds for the normalized
balanced initialization after choosing the genuine fidelity/velocity
stop to have sufficiently small death probability. A bounded core
velocity event of positive probability gives a lower weighted mass
independent of a further enlargement of the stopping threshold.

The exact BAT/LCB trace and Bayes-risk optimality give, for
s_N>=S_0 and s_(2N)<=c_*/alpha,

    R_N<=r_N:=C F(s_N)+eta T,
    F(s)=log(e+s)/[s log log(e^e+s)].                    (EBC2)

For the ordinary weighted law this follows by applying the ordinary
alive predictor and using w<=1. For the mixture, its positive age
part has integrated weighted mass at most T, so the same predictor
costs at most the additional eta T. No independent source selection
or altered physical future is involved.

For each color, SMP supplies the covariance floor, with its actual
posterior under p_ij:

    integral_(Sigma_ij not>=c_0 Psi_sigma(ell_j)Id)
                                      p_ij dt dy <=delta_i, (EBC3)

where one may use the uniform bound

    delta_i=C[p_d,i+eta T pi_i]                           (EBC4)

on the small-width range. Here p_d,i is that color's true death mass.
Indeed ell/Psi_sigma(ell) is uniformly bounded there. The sharper
RDP/SMP scale-dependent factor can be retained if useful.

The exact covariance scale is

    Psi_sigma(ell)=ell                         (sigma<1),
                  ell log(1/ell)               (sigma=1),
                  ell^(2/(1+sigma))            (sigma>1).

Take delta_i<m_*/4 by the lawful choices of stop and mixture parameter.
All these constants are fixed before band selection.

## EBC2. Use the actual half-copy decrement, not a different information

At each coarse output Y_j, split its stable noise into two independent
half-intensity noises. The intermediate observation Y_(j+1) has width
ell_(j+1). Let the joint coupling be the exact one used in HMI. Define
the nonnegative LOCAL decrement density

    q_j(t,y)=p_j(t,y)
       E[(b_(j+1)(t,Y_(j+1))-b_j(t,y))^2 | Y_j=y].       (EBC5)

This definition is at each fixed original physical time. It observes
the same original positive population twice and does not condition
the original future on the copy.

Conditional variance gives

    D_j:=integral q_j dt dy=R_j-R_(j+1)>=0.              (EBC6)

It is also the integral of the genuine stable copy heat over that
one half-intensity band. Therefore

    sum_(j=N)^(2N-1) D_j=R_N-R_(2N)<=r_N.                (EBC7)

This is stronger than using only the global O(1) entropy budget.
It uses the sharp-family trace at the LEFT edge of the selected
deep logarithmic block.

There is thus at least one common index j in {N,...,2N-1} with

    D_j<=r_N/N.                                         (EBC8)

The index is shared by both colors, because q_j is the one binary
posterior decrement of their common weighted population.

## EBC3. The same band keeps actual covariance on most outputs

Choose any tau_N>0. At the selected band, the total weighted output
mass where q_j/p_j>tau_N is at most

    integral_(q_j>tau_N p_j) p_j dt dy
                                      <=r_N/(N tau_N).   (EBC9)

The same upper bound applies to either color's mass there, since
p_ij<=p_j. Intersect its complement with the color-i covariance-good
set from EBC3. This gives a Borel set G_ij with

    integral_(G_ij) p_ij dt dy
                  >=M_i-delta_i-r_N/(N tau_N),            (EBC10)
    Sigma_ij>=c_0 Psi_sigma(ell_j)Id on G_ij,
    q_j/p_j<=tau_N on G_ij.

Take tau_N=sqrt(r_N/N), with the zero-risk case interpreted by q_j=0.
For large N, each G_ij then carries at least m_*/2 of its color's
actual weighted mass. HMI's pointwise half-copy score formula also
gives on these same sets

    ell_j^2 |grad_y b_j|^2<=C q_j/p_j<=C sqrt(r_N/N).      (EBC11)

No output-density lower bound or unrecorded pointwise covariance
statement is used. The sets G_0j and G_1j may be disjoint. Their
large masses do not imply mixing of the two colors at one output.

## EBC4. Quantitative selected-band physical-current bound

For the same positive weighted population and its PHYSICAL velocity
fluxes j_j,j_1j, HMI gives

    ell_j integral_(t_*)^T integral
           2|grad b_j dot (j_1j-b_j j_j)| dy dt
          <=C R_* sqrt(R_j D_j)
          <=C R_* r_N/sqrt(N).                          (EBC12)

This is a genuine common-posterior physical-current estimate. It has
the displayed normalization ell_j. It does not become an unweighted
information-current bound by dropping that normalization.

For N comparable to 1/alpha within the permitted floor, and eta T
no larger than C F(s_N), the available rates are

    r_N<=C alpha log(1/alpha)/log log(1/alpha),
    D_j<=C alpha^2 log(1/alpha)/log log(1/alpha),
    ell_j times absolute physical work
       <=C alpha^(3/2) log(1/alpha)/log log(1/alpha).       (EBC13)

Harmless enlarged logarithms cover the finite alpha range. The
covariance floors remain valid on the large sets in EBC10.

## EBC5. Exact boundary of this selection

Three missing inferences must be kept separate.

First, SMP's covariance is within an actual velocity posterior (and
may be within one color). It does not give a positive lower bound
for Cov(I,V|Y), nor for its signed pairing with grad b. EBC10 does
not change that fact. Nontrivial velocity covariance can remain
where the label posterior is already essentially constant.

Second, CIG's exact physical-work identity uses the multiplier
2b_y/p on the source-corrected colored-CDF work. The selected
small q_j/p_j controls ell_j grad b_j, not 1/p_j. It does not pay
that density-sensitive multiplier or its true cumulative source.

Third, the original fixed-amplitude kinetic-copy parameter z obeys

    ell=C A^(1/sigma) z^(1+1/sigma),
    dz=C A^(-1/(1+sigma)) ell^(-1/(1+sigma)) d ell.

The copy-heat decrement D_j is invariant under this reparametrization,
but the physical-current integral is not. EBC12 is a normalized
single-width estimate. The exponentially large factor needed to
convert a microscopic linear-width band to a kinetic-copy band
has not been controlled. LCB identifies exactly this factor.

EWR supplies a positive lower quantity on a fixed macroscopic copy
block; it does not supply a comparable lower quantity on every
one of these shrinking selected bands. Its copied initial overlap
can shrink with the band. Consequently a simultaneous heat and
covariance-good band EXISTS, but closing the target still requires
an exact same-population physical coercivity or signed identity
that survives the normalizations above. Entropy pigeonhole alone
does not provide that identity.

## Exact sources recovered and read

* CIG: `../2026-11-03-window/pairing_colored_cdf_information_gauge_and_multiplier.md`,
  blob `41e433c88a08cf0c184bf3f521703b0fc880d488`, together with required
  CIS `pairing_information_calibration_current_and_compact_scope.md`,
  blob `332df23aa044844b605e5bd3d0b8b9e1ff1ba6ea`.
* LCB: `../2026-11-03-window/pairing_linear_width_critical_information_bands.md`,
  blob `29af871b558691ec45387ccd7e4bcad5c6adc7ae`.
* SMP: `../2026-11-03-window/alternative_stopped_mixture_posterior_floor.md`,
  blob `744453e33900aa51ff0a9c1fe37d89575aa495df`, and RDP,
  blob `478d69dfa815241ead7a3dcee872d1626bc8653d`.
* HMI: `../2026-11-03-window/pairing_heat_aware_information_multiplier.md`,
  blob `6287d13e4f54930c171fdb519805f111a9e217bc`.
* BAT: `../2026-11-03-window/alternative_bounded_alive_spatial_trace_near_log_endpoint.md`,
  blob `05940f0e05aa4980508ae862a37c20d92e6c699e`.

The selection uses only the exact same-population risk decrement and
the already established stopped covariance floor. It is a corollary,
not a new proof of those inherited interfaces or of the target.
