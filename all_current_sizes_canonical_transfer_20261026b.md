# All-current-size first variation is representation invariant

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: auxiliary transfer theorem with proof; independent audit requested.

This identifies a way to remove a current-size-dependent representation
from a FULL SIGNED frozen-current obstruction. It does not preserve a
selected q band under canonicalization; integrating every current size
first is essential. The input periodic obstruction, if used, must be
proved separately.

Frozen inputs: `periodic_passive_baseline_and_real_prior_20261026b.md`
(PBR, 9ec408e297be41a75769e77d522464d5cfe0f234) and
`many_scale_full_horizon_passive_obstruction_20261026b.md`
(FHP, 653720384456ed3692ba3bc63b8c25e5154eb595).

## ACT1. Exact representation invariance after integrating all q

Let P be a fixed joint state/color probability prior, 0<=F<=1, and let
Sigma be a fixed positive observation covariance. Given the hidden state
z, suppose J_(q,z) is a symmetric vertical increment and
E J_(q,z)^2<=L^2q. Let its mixed Levy measure be

    K_z(dw)=integral_0^infinity nu(dq) Law(J_(q,z))(dw),
    nu(dq)=c_alpha q^(-1-alpha)dq.

Assume it has fixed two-sided stable bounds. Let m be the PRE-posterior
of F given Z+N_Sigma and put psi_(z,F)(o)=2F m(o)-m(o)^2. Its absolute
value is bounded by two. Define T_q by its usual passive first variation.
Then

    integral_0^infinity nu(dq) T_q
      =E_(z,F) integral K_z(dw) integral psi_(z,F)(o)
                               Delta_(z,w)G_Sigma(o)do,   (ACT1.1)

where

    Delta_(z,w)G_Sigma(o)
      =[G_Sigma(o-z-w e_v)+G_Sigma(o-z+w e_v)]/2
                                             -G_Sigma(o-z).

This expression depends only on K_z, not on its representation by q and
Gaussian marks. All operations are justified absolutely in L1: if
ell=e_v^T Sigma^(-1)e_v, Taylor's second-order estimate and boundedness give

    ||Delta_(z,w)G_Sigma||_1<=C min(1,w^2 ell),
    E||Delta_(z,Jq)G_Sigma||_1<=C min(1,q ell),
    integral_0^infinity q^(-1-alpha)min(1,q ell)dq<infinity.              (ACT1.2)

Symmetry permits replacing each increment law by the displayed symmetric
second difference. Thus no unsymmetrized first-moment integral is used
when 2alpha>=1, and no derivative of a merely measurable coefficient or
of the prior is required. Formula (ACT1.1) proves the representation
invariance for every fixed copy covariance and amplitude a.

## ACT2. Uniform stable bounds give a canonical uniformly bi-Lipschitz map

Let sigma=2alpha and let the scalar even density satisfy

    lambda |w|^(-1-sigma)<=K_z(w)<=Lambda |w|^(-1-sigma).

Use the fixed reference density K_0(b)=c_sigma|b|^(-1-sigma). For b>0
define T_z(b) by positive-tail matching,

    integral_(T_z(b))^infinity K_z(w)dw
                       =(c_sigma/sigma)b^(-sigma).       (ACT2.1)

The tails are continuous and strictly decreasing, so this defines a
unique increasing onto map, and odd reflection defines it on R. It obeys

    l_0 b<=T_z(b)<=L_0 b,
    l_0=(lambda/c_sigma)^(1/sigma),
    L_0=(Lambda/c_sigma)^(1/sigma).

The chain rule for absolutely continuous monotone inverses gives almost
everywhere

    T_z'(b)=c_sigma b^(-1-sigma)/K_z(T_z(b)),
    (c_sigma/Lambda) l_0^(1+sigma)
          <=T_z'(b)<=(c_sigma/lambda)L_0^(1+sigma).        (ACT2.2)

Hence T_z is odd and uniformly bi-Lipschitz, with constants depending
only on the fixed ellipticity bounds and sigma. Measurability in z,b
follows from measurability of the tail and its monotone inverse.
By construction (T_z)_#(K_0 db)=K_z dw. The standard Brownian/stable-clock
subordination identity therefore gives

    integral nu(dq) Law(T_z(B_q))=K_z(dw).                 (ACT2.3)

The canonical maps are independent of q. By ACT1, replacing the original
q-dependent maps by these canonical maps leaves the ALL-q first variation
unchanged at each fixed copied horizon, covariance and amplitude.

For the q-dependent linear maps used in MPF/PBR, the Gaussian-envelope
calculation of MPF6 supplies exactly the required fixed stable bounds.
Thus ACT2's constants are independent of the number of coded scales.

## ACT3. Real-line transfer works for all q on a finite h interval

Use PBR4's periodic experiment and long-interval real probability priors.
For each fixed q,h,a, their averaged first variations converge. FHP gives
the uniform majorant

    E_copy|T_q|<=C min(1,q h^(-1/alpha)).                  (ACT3.1)

For 0<h_-<h_+<infinity,

    integral_(h_-)^(h_+) dh integral_0^infinity nu(dq)
                                  min(1,q h^(-1/alpha))
       =C integral_(h_-)^(h_+) dh/h<infinity.             (ACT3.2)

Consequently dominated convergence upgrades PBR4 to ALL q>0 on this
finite copied-horizon interval, including the fixed amplitude average.
This order is useful: truncate h first, transfer the real prior while
retaining all q, and only then canonicalize by ACT1.

## ACT4. Conditional full signed obstruction transfer theorem

Suppose a family of periodic uniform-prior examples has fixed odd
Lipschitz jump bounds and fixed stable ellipticity, each equals a common
additive map outside a finite union of compact q bands, and its full
signed q/h budget tends to +infinity. PBR2--3 ensure full absolute
integrability for each member of this family.

For any desired lower bound R>0 perform these steps in order.

1. Choose a periodic example whose full signed budget exceeds R+3.
   Its absolute integrability permits choosing 0<h_-<h_+<infinity so
   the integral over ALL q and h in [h_-,h_+] exceeds R+2.
2. Use ACT3 and a sufficiently long actual real-line uniform probability
   prior to make that same ALL-q, finite-h integral exceed R+1.
3. Replace its q-dependent maps by the canonical maps of ACT2. ACT1
   preserves the integral exactly and keeps fixed bi-Lipschitz bounds.
4. For this canonical real-prior example, (ACT3.1--2) give absolute
   integrability on all q and the chosen h interval. Choose
   0<q_-<q_+<infinity so truncating to [q_-,q_+] loses less than one.

The result is an ACTUAL real-line probability prior with one canonical
q-independent map at each state and a FULL finite signed rectangle

    integral_(h_-)^(h_+) dh integral_(q_-)^(q_+) nu(dq)
                          integral da/a E_copy T_q > R.  (ACT4.1)

Thus a separately established periodic full signed divergence transfers
to the original scalar frozen Gaussian/canonical-clock framework. This
is stronger than a union-of-bands positive-part statement. It still says
nothing about the ability of a bounded-source classical physical solution
to realize the frozen priors, about integrated source/energy, or about
the unrestricted Holder target.
