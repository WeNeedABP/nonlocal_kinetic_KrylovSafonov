# Two-sided heat-loss cost of a bounded future-source addition

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: written auxiliary proof; independent audit requested. It controls
addition of one bounded source remainder to a COMMON earlier pair.
It does not identify different q-Palm incoming pairs.

## FSH1. Statement at one observed pair

Let mu be a finite positive measure and let nu,rho be positive measures
satisfying

    0<=nu<=C mu,   0<=rho<=K mu,   0<K<=1/2,

where C is finite but may be large. Put

    A=mu+nu, B=rho, Ctot=A+B.

Observe all measures through the SAME positive noise kernel O and
write `m=mu*O`, `a=A*O`, `b=B*O`, `c=a+b`. Suppose the observation
noise's shift relative entropy in a fixed heat direction e obeys

    E_Z KL(O(z)dz || O(z+sqrt(q)Z e)dz)<=q eta/2,
    Z~N(0,1), eta>=0.                                  (FSH1)

For any positive pair (p,u), write

    L_q(p,u)=H(p,u)-H(G_q^e p,G_q^e u),
    H(p,u)=integral u log(u/p).

Then the actual heat-loss perturbation obeys

    |L_q(m,a+b)-L_q(m,a)|
       <=2K [mass(mu)+mass(Ctot)] min(1,q eta),          (FSH2)

and consequently

    integral_0^infinity
      |L_q(m,a+b)-L_q(m,a)| dq/q^(1+alpha)
       <=2K [mass(mu)+mass(Ctot)] eta^alpha
                                           /[alpha(1-alpha)]   (FSH3)

for 0<alpha<1. The constants do NOT depend on the large cap C.
For the regularized entropy psi of REG, these are exactly the heat
losses before and after adding b to the original recent numerator,
since a=m+n is the augmented numerator.

The case K=0 is immediate. A common independent extra observation
can be included in O. The assertion is conditional on each retained
label and therefore can be averaged over labels afterwards.

## FSH2. Exact mixing identity

Define the nonnegative binary mixing entropy

    S(a,b)=integral[(a+b)log(a+b)-a log a-b log b].

It is equivalently `-H(c,a)-H(c,b)`, so its integrals are finite
and unambiguous even when individual differential entropies are not.
All relative entropies here are finite: a/m lies in `[1,1+C]`,
b/m lies in `[0,K]`, and a/c,b/c lie in `[0,1]`.

Algebra at the input and output yields

    L_q(m,a+b)-L_q(m,a)
       =L_q(m,b)-L_q(c,a)-L_q(c,b).                     (FSH4)

Each term on the right is nonnegative before its displayed sign,
by common-channel data processing. Thus an absolute bound follows
by paying these three heat losses separately. This identity keeps
the denominator change in the mixing term exactly; it is not a
false subadditivity assertion for arbitrary varying priors.

## FSH3. Rare numerator and complement estimates

If a positive raw numerator D satisfies `D<=K P` relative to a raw
prior P, its observed ratio u lies in `[0,K]`. The affine part
`u log K` cancels under heat. Since
`-K/e<=u log(u/K)<=0`, its heat loss has the cap

    L_q(P*O,D*O)<=K mass(P)/e.                          (FSH5)

OFE2's posterior relative-entropy comparison and FSH1 also give

    L_q(P*O,D*O)<=J_(q,log)<=K mass(P)q eta/2.          (FSH6)

This applies both to `(mu,B)` and `(Ctot,B)`, because
`B<=K mu<=K Ctot`.

For the complement pair `(Ctot,A)`, set the observed rare ratio
`p=b/c`. At the raw level `B/Ctot<=K`, hence after observation
`0<=p<=K` and `a/c=1-p` lies in `[1-K,1]`. The curvature of
`u log u` on this interval is at most `1/(1-K)`. Conditional
Jensen therefore gives

    L_q(c,a)<=K^2 mass(Ctot)/[2(1-K)].                  (FSH7)

For its direct jump divergence, the same curvature bound gives

    D_log(1-p||1-p')<=(p-p')^2/[2(1-K)].

OFE1 applied to the raw bounded label `B/Ctot` gives

    L_q(c,a)<=J_(q,log)(c,a)
                  <=K^2 mass(Ctot)q eta/[8(1-K)].      (FSH8)

No latent covariance or density is assumed in these estimates;
FSH1 is a property of the added common observation only.

Combining FSH5--8 with K<=1/2 proves FSH2, with the deliberately
loose constant 2. Integration of
`min(1,q eta)q^(-1-alpha)` gives
`eta^alpha/[alpha(1-alpha)]`, proving FSH3.

## FSH4. Future Gaussian clock pays the inverse scale

A directly relevant conditional case is an observation containing
an independent full-phase Gaussian with covariance Sigma_ell>0.
Any further common independent observation can be treated as a latent
additive variable. Gaussian shift comparison gives FSH1 with

    eta=e^T Sigma_ell^(-1)e.

For the isotropic velocity Gaussian clock of SDE, let

    Sigma_ell>=sum_(0<r_j<ell)q_j L_(r_j)L_(r_j)^T,
    L_r=(-r I_d,I_d)^T.

Use separated time bands in `(0,ell)` and let M_ell be the minimum
of their clock masses. Conjugating by `diag(ell I_d,I_d)` as in STE2
shows, for e=L_ell theta or e=L_0 theta with fixed |theta|=1,

    eta<=C/M_ell,
    E eta^alpha<=C_T/ell, 0<ell<=T.                   (FSH9)

The second inequality is exactly the negative moment of order alpha
for a stable lower clock intensity of exponent alpha. A finite upper-q
cutoff changes the constant but preserves this bound on bounded time
intervals. A common positive temperature multiplying both clock
covariance and inserted heat is retained in eta and cancels in this
comparison. Additional spatial blur can only reduce eta.

If the actual future-source remainder satisfies
`rho<=K_ell mu`, `K_ell<=a_max(1-exp(-ell/h))`, choose ell small
enough that K_ell<=1/2. With uniformly bounded conditional masses,
FSH3--9 give

    E integral_0^infinity |Delta L_q|dq/q^(1+alpha)
       <=C K_ell/ell<=C a_max/h.                      (FSH10)

This bound is uniform in spatial observation blur. It explicitly
uses the future clock covariance and the small birth-remainder cap,
not a frozen-prior directional comparison.

FSH9 is stated here for the isotropic Gaussian clock already covered
by SDE/STE. For a direction-marked rank-one clock, the same conclusion
requires its separately proved full-phase inverse Gram bound. One
must not replace that hypothesis by a scalar clock mass without the
angular spanning argument.

## Scope of the advance

FSH10 permits a two-sided comparison after removing or adding a
bounded positive future-birth remainder from the numerator of one
common earlier observed pair, for current or terminal heat directions
covered by its inverse covariance bound. The reference old population
is retained exactly, and the large recent ratio cap C=1/h is absent
from the perturbation constant.

This does not compare tilted and current-direction losses of the
remaining dominant pair. Nor does it remove the current-atom
q-dependent response of the future-source value; that response is
not a single common B independent of q. Those are separate actual-
law obligations in TTH and remain open.

