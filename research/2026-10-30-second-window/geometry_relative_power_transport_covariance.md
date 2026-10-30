# A relative-power transport covariance bound from observation moments

Date: 2026-10-30. Author: /root/label_geometry.
Status: elementary proof; independent reconstruction requested.
This improves a coefficient of spatial Fisher information. It is not
the unblurred transport bound WPP8, and it does not move HSC's source
estimate onto a heat trajectory.

## RPC1. General observed priors

Let finite latent priors mu,nu satisfy 0<=nu<=M mu, with masses B,L>0.
Pass both through the same observation. Its velocity coordinate is

    Y=V+Z_R,

where the added noise is independent of the latent prior and
E|Z_R|^q<=C_q R^q for one q>2. Other observed coordinates may include
physical time, noisy position or retained history. The noise in those
coordinates may be correlated with Z_R; the same channel is used for
both priors.

Write m,n for the output measures, r=dn/dm, and p>1. Assume

    H_p=integral m r^p<infinity.

At every nonzero output fiber define b_m,b_n as the conditional means
of the original velocity. Equivalently,

    b_m=Y-E_mu[Z_R|observation],
    b_n=Y-E_nu[Z_R|observation].                    (RPC1)

This defines their difference even without a global latent first moment.
Conditional noise moments are finite almost everywhere, and Y is a
finite displayed coordinate. The relative-power covariance is

    D_p=integral m r^p |b_n-b_m|^2.

Then

    D_p<=2 C_q^(2/q) R^2 H_p^(1-2/q)
           [B^(2/q) M^(2p/q)
                      +L^(2/q) M^(2(p-1)/q)].       (RPC2)

## RPC2. Proof

Put z_m=E_mu[Z_R|observation], z_n=E_nu[Z_R|observation]. Conditional
Jensen and independence of the added noise give

    integral m |z_m|^q<=B C_q R^q,
    integral n |z_n|^q<=L C_q R^q.

Holder with exponents q/2 and q/(q-2), followed by r<=M, gives

    integral m r^p |z_m|^2
      <=(B C_q R^q)^(2/q)
           [integral m r^(p q/(q-2))]^((q-2)/q)
      <=C_q^(2/q) R^2 B^(2/q)
                                 M^(2p/q)H_p^(1-2/q).

Using n as the measure in the analogous calculation gives

    integral m r^p |z_n|^2
      =integral n r^(p-1)|z_n|^2
      <=C_q^(2/q) R^2 L^(2/q)
                           M^(2(p-1)/q)H_p^(1-2/q).

Finally |b_n-b_m|^2=|z_n-z_m|^2<=2|z_n|^2+2|z_m|^2. This proves RPC2.
Zero recent fibers contribute zero and require no conditional mean for
nu there.

## RPC3. The actual recent-age specialization

For a fixed retained source, L is independent of age, B is the finite
old mass on the admitted observation window, and M=1/h. Jensen gives

    H_p>=L^p/B^(p-1).

For h<=1, RPC2 therefore implies

    D_p<=C_(B/L,p,q) C_q^(2/q) R^2 h^(-2p/q) H_p.   (RPC3)

The explicit two terms before combining them have coefficients
(B/L)^(2p/q)h^(-2p/q) and
(B/L)^(2(p-1)/q)h^(-2(p-1)/q), respectively.

Choose q>2p when that moment is available. Then eta=2p/q<1, which is
strictly better than the inverse-age coefficient in the crude covariance
cap. The IMO Student-three observation permits any q<3, so it already
gives such an improvement for p<3/2. A Student-five observation permits
q=4 and gives eta=p/2. The KOU joint observation also has such moments
for its stated tau>4, although its exact current identity separately
eliminates the transport commutator along its own prescribed trajectory.

No exponential moment of the original velocity was used. Correlated
position/velocity observation noise is allowed because the proof only
uses its conditional Jensen inequalities and unconditional q-moment.

## RPC4. Exact use and limit of the improvement

Let

    F_p=integral m r^p |grad_x log r|^2.

PCE's actual transport production satisfies

    |P_p|<=p(p-1) D_p^(1/2)F_p^(1/2).

Thus a common spatial heat observation can pay this Fisher term. At
R(h)=h^(1/sigma), RPC3 makes its remaining coefficient proportional to
h^(2/sigma-eta)H_p. To absorb that coefficient into the available
H_p/h age damping, a heat speed of order

    a'(h)=C h^(1+2/sigma-eta)

is sufficient, with a structural constant also depending on the fixed
mass ratio and the chosen power. Its resulting position standard
deviation is of order h^(1+1/sigma-eta/2), which is o(h) when eta<1
and sigma<2.

This is only an algebraic Fisher payment with a retained positive
position blur. HSC/TSE give their fixed-source bounds after removing
base observation at each fixed age and velocity scale. They do not
provide a uniform estimate on this heat trajectory. RPC3 alone therefore
does not prove WPP8, a joint-source bound, or the original Holder target.
