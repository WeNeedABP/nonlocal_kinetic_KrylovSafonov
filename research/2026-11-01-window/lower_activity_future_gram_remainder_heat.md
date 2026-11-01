# The actual future Gram pays bounded-remainder heat loss

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: written same-law auxiliary estimate; independent reconstruction
requested. This uses the lower stable activity and the actual future
clock covariance. It does not bound the physical recent component or
the signed add-one response E_resp in TTH2.

## FGR1. Conditional setting and latent ratio bound

Fix s<t, put l=t-s>0, and retain the actual future non-A clock omega.
Assume its deterministic intensity has the stable lower bound
`nu(dq)>=c q^(-1-alpha)dq` on 0<q<q0, with alpha=sigma/2 in (0,1),
the stable upper bound `nu(dq)<=C q^(-1-alpha)dq` throughout its support,
and the fixed upper-q cutoff. Let

    Gamma_l(omega)=sum_(s<r<=t) q_r L_(r-s)L_(r-s)^T,
    L_a=(-a I,I)^T.

The observation contains the independent Gaussian covariance
`theta Gamma_l`, with theta>0, plus any other common convolution noise
(including gamma_e^x and the fixed rational p_R^v).

At the LATENT pre-observation level let m^lat_omega be the actual old
weighted population and b^lat_omega the future-birth remainder. The
required measure inequalities are

    m^lat_omega>=rho_omega,
    0<=b^lat_omega<=K rho_omega<=K m^lat_omega,
    mass(m^lat_omega)<=M,                              (FGR1)

uniformly in omega. In the actual Doob family, K is
`a_max(1-exp(-l/h))` and M is a fixed old-mass bound (two for USP, four
for TCP). The remainder may depend arbitrarily on the entire future
clock and on the incoming physical history. No independence of b and
omega is used.

Let (m,b) be the observed pair. For 0<=a<=l define its extra heat loss

    L_q^a(b,m)=H_log(m,b)-H_log(G_(theta q)^(L_a)(m,b)).

The bound will hold uniformly in a in this kinetic cone. All integrals
are conditional on omega first, then averaged over that SAME clock.

## FGR2. A Gaussian relative-Fisher estimate with the correct amplitude

For any positive Gaussian covariance S in phase space, a measure f
observed through that Gaussian and additional common convolution has
directional Fisher bound

    integral f (z.grad log f)^2
                                  <=mass(f) z^T S^(-1) z. (FGR2)

Proof: the score is the conditional mean of minus S^(-1) times the
Gaussian noise. Conditional Jensen followed by its Gaussian second
moment proves the bound. It does not require any moment or density of
the latent prior. Additional independent observation noise is included
in the conditioning and causes no change to the proof.

The latent bound b^lat<=K m^lat is preserved by common observation.
Using `(u-v)^2<=2u^2+2v^2`, FGR2 therefore gives

    integral b [z.grad log(b/m)]^2
       <=2 mass(b) z^T S^(-1)z
                         +2K mass(m) z^T S^(-1)z
       <=4 K M z^T S^(-1)z.                           (FGR3)

Use S=theta Gamma_l+theta u L_a L_a^T while adding heat variance u.
The relative entropy dissipation identity, first with positive
regularization, yields

    0<=L_q^a(b,m)
       <=2 K M log det[I+theta q L_a^T(theta Gamma_l)^(-1)L_a]
       =2 K M log det[I+q L_a^T Gamma_l^(-1)L_a].      (FGR4)

The theta factors cancel. The existing extra covariance gamma_e can be
discarded in the upper bound by matrix order; the rational noise need
not be assigned a Gaussian covariance.

There is also the independent entropy-cap bound

    L_q^a(b,m)<=K M/euler.                             (FGR5)

Indeed if N=mass(b), then H_before<=N log K and, by Jensen under the
old probability, H_after>=N log(N/mass(m)). Their difference is at
most `N log(K mass(m)/N)<=K mass(m)/euler`. This remains true for
singular latent measures after the positive Gaussian observation.

Equations FGR4--5 imply a bound of the form

    L_q^a(b,m)<=C K M min(1,q A_l),
    A_l=sup_(0<=a<=l) ||L_a^T Gamma_l^(-1)L_a||.        (FGR6)

The matrix norm may be used because the rank is d. Constants depend
only on dimension and fixed clock normalization.

## FGR3. Lower activity supplies the inverse Gram scale

Use the first and last quarters of (s,t], and let S1,S2 be their sums
of q marks. They are positive almost surely. For a phase covector
(xi_x,xi_v), Jensen within each time band gives

    (xi_x,xi_v)^T Gamma_l (xi_x,xi_v)
      >=S1 |xi_v-rbar1 xi_x|^2+S2 |xi_v-rbar2 xi_x|^2,

where rbar1/l belongs to [0,1/4] and rbar2/l to [3/4,1]. The two row
vectors `(-rbar_i/l,1)` have separation at least 1/2 and uniformly
bounded norms. Their two-dimensional Gram matrix is uniformly positive.
Consequently

    Gamma_l>=c min(S1,S2) diag(l^2 I,I),
    A_l<=C/min(S1,S2).                                (FGR7)

For completeness, a truncated stable clock sum S over an interval of
length Delta has Laplace transform

    E exp(-u S)=exp[-Delta integral(1-exp(-u q))nu(dq)].

The lower small-q intensity implies that its exponent is at least
`c Delta u^alpha` for u>=u0. Mellin integration therefore gives

    E S^(-p)<=C_p[1+Delta^(-p/alpha)],      p>0.        (FGR8)

This proof uses only the small-q LOWER bound; an upper cutoff does not
invalidate it. With p=alpha and Delta=l/4, and l in a fixed bounded
time range, FGR7--8 imply

    E A_l^alpha<=C/l.                                 (FGR9)

Independence of the two band sums is available from the Poisson clock
but is not needed for the last inequality: `min(S1,S2)^(-alpha)` is
at most S1^(-alpha)+S2^(-alpha).

## FGR4. The same-law scale-integrated remainder bound

Integrating FGR6 against the stable upper bound on nu gives

    integral_0^qmax L_q^a(b,m)nu(dq)
       <=C K M A_l^alpha.

Indeed `integral_0^infinity min(1,q A)q^(-1-alpha)dq`
is a finite constant times A^alpha. Equivalently one may integrate
the logarithmic determinant in FGR4; its scalar integral is
`[pi/(alpha sin(pi alpha))] A^alpha`.

Average over the actual future clock only AFTER this conditional
estimate. FGR9 yields

    sup_(0<=a<=l) E_omega integral L_q^a(b,m)nu(dq)
                                          <=C K M/l. (FGR10)

The supremum denotes a uniform bound for each admitted measurable
direction a; FGR7 supplies a common right side, so it also controls
the expected supremum of the corresponding upper bounds. Constants
are independent of spatial observation e and of theta>0.

For the actual future-birth cap,

    K<=a_max min(l/h,1),

the right side is at most C/h near the physical diagonal. Thus its
terminal-lag integral over 0<l<epsilon costs at most C epsilon/h when
epsilon<=h. Its strip average is O(1/h), the allowable logarithmic
scale, with no spatial derivative or unknown source trace.

## FGR5. Why it separates from the physical recent component

For a FIXED old pair m and a fixed common observation G, define

    L_m(n)=integral n log(n/m)-integral(Gn)log[(Gn)/(Gm)].

This functional is convex in n. For a smooth variation delta n its
second derivative is

    integral (delta n)^2/n - integral(G delta n)^2/(Gn)>=0,

by conditional Cauchy--Schwarz for the positive kernel G. Positive
regularization and monotone/convex approximation handle zeros.
Moreover L_m(c n)=c L_m(n): the log c terms cancel because G preserves
mass. A convex degree-one homogeneous functional is subadditive, hence

    L_m(a+b)<=L_m(a)+L_m(b).                           (FGR11)

In the actual terminal Doob pair, n=eta n_phys+b, with
`eta=exp(-l/h)` and 0<=b^lat<=K rho. Apply FGR11 conditionally on the
SAME future clock and then FGR10. It follows that

    E integral L_q^a(n,m)nu(dq)
       <=eta E integral L_q^a(n_phys,m)nu(dq)+C K M/l. (FGR12)

Thus the clock-dependent future remainder is paid at positive
temperature. The unbounded-label part is explicitly the physical
recent cohort carried from current time s, with the actual terminal
old denominator m retained. No old-denominator replacement is made.

## FGR6. Quadratic version with a two-sided approximation

For H_2(m,b)=integral b^2/m, its Gaussian heat dissipation is
`integral m |grad(b/m)|^2`. The same score proof, using b<=K m, gives
the directional bound C K^2 M z^T S^(-1)z. Hence the preceding
calculation yields

    E integral L_(q,2)^a(b,m)nu(dq)<=C K^2 M/l.        (FGR13)

For fixed m, the quadratic heat loss is a nonnegative quadratic form
in its numerator (the conditional-variance form from HSR). Its square
root satisfies the triangle inequality. For any eta0 in (0,1),

    L_2(a+b,m)>=(1-eta0)L_2(a,m)
                              -(eta0^(-1)-1)L_2(b,m),
    L_2(a+b,m)<=(1+eta0)L_2(a,m)
                              +(1+eta0^(-1))L_2(b,m). (FGR14)

These bounds survive q integration and clock averaging. Near l=0,
K^2/l<=C l/h^2; its lag integral divided by epsilon is at most
`C epsilon/h^2`, tending to zero at fixed h uniformly in e.

## FGR7. Exact remaining obligation

The actual physical component has only the crude latent cap
`n_phys<=C rho/h`. Applying the same argument to it gives a bound
of order 1/(h l), which is NOT integrable at l=0. FGR does not improve
that physical term. It also does not compare losses in the two
directions L_0 and L_l for that term.

Finally FGR11 is an upper bound on a positive heat loss. It is not a
lower bound on TTH's signed add-one response E_resp. The latter changes
the future clock configuration and its projected birth potential; its
exact convex remainder and signs must remain. No label averaging or
source-gauge argument in this note identifies those two operations.

The next task is narrowed to the physical recent component in FGR12,
under its actual evolution and the already present future Gram. The
bounded future-remainder heat edge has an explicit lower-activity
payment; the physical directional heat/transport comparison is still open.
