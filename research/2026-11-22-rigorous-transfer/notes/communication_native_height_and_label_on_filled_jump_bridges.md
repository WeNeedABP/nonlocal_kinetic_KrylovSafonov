# Original height and exact-label payment on filled jump interiors

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **NBI35**.
Status: **proved auxiliary carrier estimate; independent audit requested**.

The actual Stein dilation bridge can fill each original velocity jump
without changing its endpoint or original path law. This note computes
the EXACT occupation kernel of its interior. A finite variance cutoff
gives a full stable-kernel dominator. Consequently the new unscaled
height and exact-classifier resources pay the ORIGINAL field throughout
the added bridge occupation, not only at its endpoints. The separate
calendar and diffusion clocks remain explicit and unresolved.

## 1. One existing law and its original source resources

Let an already constructed kinetic experiment have original operational
time u, a finite expected terminal time U, and predictable velocity-jump
row

    lambda_*<=q_u(w)=q_u(-w)<=Lambda_*,
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.

The row may depend on all retained past or mode variables. Its original
calendar time t and spatial point x are continuous through every
velocity jump. The jump that terminates the experiment, if any, retains
its full true receiving value. Write mu for its live sender occupation,
including the immutable entrance bit I and every retained source index.
The terminal-jump compensator is read with the usual predictable live
indicator, so that this last receiver is included.

Let the same field X(t,x,v) take values in [0,1] and the exact value I at every live
sender. Assume

    D_X=int mu(dz,dI) int |X(z+w)-I|nu(dw)<infinity.      (N1)

Let F_I be the complete nonnegative original own height, with its full
receiving paired positive curvature

    P_(F_I)(z)=(1/2)int(delta_w^2 F_I(z))_+nu(dw).

Assume also

    H_mu=int F_I(z)mu(dz,dI)<infinity,
    P_mu=int P_(F_I)(z)mu(dz,dI)<infinity.               (N2)

For the IPB/BPC native experiment, N2 follows from its full unscaled
curvature ledger and HOC35, exact
**1f6ae9bacfcf37fc4adba60e7e1de1118b07ea87**, audited at
**894aee087eec56bb68ea870a57e5b81e028be9d4**. The exact saturated
classifier in SCP35, or BBC35's direct height classifier, gives
D_X=O(alpha). The full original rows in each physical/residual mode
are even and satisfy fixed bounds. No collapsed-law representation is
needed for this application.

## 2. Mark the original jump by its Gaussian variance

Put beta=sigma/2. There is a positive dimensional constant c_beta such
that

    nu(dw)=c_beta int_0^infinity a^(-1-beta)g_a(w)da dw, (N3)

where g_a is N(0,a Id). At a fixed actual sender define

    bar_q(z,a)=int q(z,w)g_a(w)dw,
    f_(z,a)(xi)=q(z,sqrt(a)xi)/bar_q(z,a).

The variance-mark intensity is

    c_beta bar_q(z,a)a^(-1-beta)da,

and, conditional on that mark, the endpoint displacement has density

    q(z,w)g_a(w)/bar_q(z,a).

This is an exact marking of the original jump measure. In particular
the conditional variance-mark distribution given the true displacement
w is proportional to a^(-1-beta)g_a(w)da; the source row cancels.
Thus this marking can be attached to an existing law. It does not
replace that law by a different jump process or assert independence
of future variance marks from the original history.

The normalized even Gaussian tilt f_(z,a) is bounded above and below
by structural positive constants. The audited SDR construction,
`research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
exact **ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4**, supplies an actual
continuous martingale Y_s, 0<=s<=1, with Y_0=0, endpoint density
f_(z,a)g_1, and one-time density

    s^(-d/2) f_(z,a)(y/sqrt(s))g_1(y/sqrt(s)).          (N4)

Its bracket matrix per unit s lies between fixed positive matrices.
Disintegration over its endpoint attaches this bridge to the ORIGINAL
jump, preserving that jump and every original physical path. The
weighted-parameter construction in SDR6 covers all actual parameters
simultaneously: the expected sum of min(a,1) over the stopped jumps is
finite by N3 and E U<infinity. No exceptional parameter is silently
evaluated at an actual jump.

Fill only the jumps whose variance mark satisfies 0<a<=A, with fixed
finite A>0. Give such a bridge added operational duration a, and use
displacement sqrt(a)Y_s at fraction s. Its bracket per unit added time
has the same structural ellipticity bounds. During it freeze the
ORIGINAL calendar time and spatial point at the sending values. The
original jump endpoint, including a terminal receiver, is unchanged.
Larger variance marks remain literal unfilled original jumps.

## 3. Exact interior kernel and full-tail domination

Let b_A denote the added bridge occupation, with the original sender
bit I attached. Conditional on a and the original source, the interior
displacement y at fraction s has density

    [q(z,y/sqrt(s))/bar_q(z,a)]g_(as)(y).

Multiplying by the original variance-mark intensity and the actual
added time a ds cancels bar_q exactly. Therefore for every nonnegative
test Phi,

    int Phi(t,x,v+y,I)b_A(d(t,x,v+y,I))
      =int mu(dz,dI)int K_A(z,y)Phi(t,x,v+y,I)dy,

    K_A(z,y)=c_beta int_0^A a^(-beta)da int_0^1
                                      q(z,y/sqrt(s))g_(as)(y)ds. (N5)

The source q in N5 is the SAME original row frozen for that actual
jump. It is evaluated at the scaled original increment y/sqrt(s),
not refitted to a receiving state. The kernel is even in y. Its mass
satisfies

    int K_A(z,y)dy
       =c_beta int_0^A a^(-beta)bar_q(z,a)da
       <=C Lambda_* A^(1-beta).                       (N6)

The elementary Gaussian bound

    g_b(y)<=C_(d,sigma)b^(sigma/2)|y|^(-d-sigma)

holds for every b>0 and nonzero y. Inserting b=as in N5 gives the
GLOBAL, full-receiver bound

    0<=K_A(z,y)<=C Lambda_* A |y|^(-d-sigma).           (N7)

Indeed a^(-beta)(as)^beta=s^beta, whose integral in s is finite,
and the remaining a integral is A. No near/far receiver split or
receiving regularity of q is needed. N6 also gives

    E[added bridge clock] <= C Lambda_* A^(1-beta) E U. (N8)

Finite marked truncations prove N5 first. Nonnegative convergence,
N8 and the actual SDR concatenation/endpoint construction justify all
the displayed occupation identities for the complete selected jumps.

## 4. Original height and native bit on the whole added carrier

At an exact binary sender, N5 and N7 imply

    int |X(t,x,v)-I| db_A <= C Lambda_* A D_X.          (N9)

This evaluates the ORIGINAL common field at each actual inserted
interior phase. It is not an endpoint-only conditional feature.

Evenness of K_A and nonnegativity of the reflected original receiver
give the sharper unscaled-height estimate

    int K_A(z,y)F_I(z+y)dy
      =F_I(z)int K_A(z,y)dy
                      +(1/2)int K_A(z,y)delta_y^2F_I(z)dy
      <=C Lambda_*[A^(1-beta)F_I(z)+A P_(F_I)(z)].

Consequently

    int F_I db_A
          <=C Lambda_*[A^(1-beta)H_mu+A P_mu].         (N10)

All full exterior values are retained. The paired form is essential
when sigma>=1; no possibly divergent first height increment is used.
For the native balanced laws and a fixed A, N10 is a structural
UNSCALED original-height bound, while N9 is O(alpha).

These are occupation estimates. They do not assert a maximal bound
for F_I or for X along every inserted bridge, and they do not apply
the original source inequality at those new interior phases.

## 5. A genuine martingale feature on each same-endpoint bridge

On a selected actual jump define, using its progressively revealed
bridge and its frozen original source and variance mark,

    M_s=E[X(true endpoint)|bridge information through s].

This is a bounded martingale with its actual endpoint X. Its initial
mean need not equal the sender bit I. Summed over ALL selected jumps,
conditional Jensen, Doob, and the ORIGINAL compensator give

    E sum |M_0-I| <= Lambda_* D_X,
    E sum [M]_1 <= Lambda_* D_X,
    E sum sup_(0<=s<=1)|M_s-I|^2 <=4 Lambda_* D_X.       (N11)

For the bracket statement, use
Var(X(endpoint)|source,a)<=E[(X(endpoint)-I)^2|source,a],
and |X(endpoint)-I|^2<=|X(endpoint)-I|. Doob applied to the
martingale M_s-I gives the last assertion. The source knows I and a
before the private endpoint is revealed. Nonnegative sums allow
exhaustion over infinitely many selected jumps.

Thus there are both an original-field interior fidelity estimate N9
and a same-endpoint martingale with a paid total quadratic variation
N11. Identifying this martingale with a function of the current phase
alone would be an extra claim: it retains the original incoming row
and source history. No such identification is made.

## 6. Exact scope and the remaining spatial clock problem

The construction preserves the original path at all original times,
the original immutable bit, every true endpoint, and every true exit
receiver. It adds a declared observation/operational carrier. A bridge
may leave the original source box before its endpoint; the fields in
N9--10 are globally defined receiving fields, and no original PDE or
generator identity is asserted on that excursion. It is not an
unannounced source-valid continuation or a new zero boundary value.

The original transport increments are dX=V dt on the original physical
pieces. The inserted uniformly elliptic diffusion increments occur
while dt=dX=0. Hence the local kinetic Krylov theorem, which advances
space on its diffusion clock, cannot be applied merely because the
filled velocity is a continuous uniformly elliptic martingale on
each added interval. The complete clock and its physical range must
remain in any subsequent entropy or geometric argument.

SDR already supplied exact same-law martingale filling; this is not
claimed as new. The Nov20 arithmetic-height bridge theorem, exact
**3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33**, controls a different
conditional ENDPOINT-height feature at intermediate observations.
GHP34, exact **a08e39ddbd247fde6bc0539712301b39d13721bf**, pays a
same-base Gaussian history profile while retaining its entrance and
clock-shape costs. Those complete sources were read. N5--10 instead
evaluate the original Fi and X at the actual INTERIOR receiving
velocity and use the newly available full P_F and exact J1_X budgets.

The next concrete action is to test the separate-clock local entropy
or spatial-current identity using N9--11, retaining the incoming-history
and physical-transport terms. No spatial density, same-clock overlap,
or unrestricted Holder conclusion is inferred here.

Range clarification after independent review: the predecessor
**35f533042c9bda928374425e8e70ecd2e23b72d6** is preserved exactly at
`communication_nbi_predecessor_35f53304.md`. The hypothesis X in [0,1]
is now explicit; it was already the actual saturated-classifier range
and is used in N11. No other formula changed.
