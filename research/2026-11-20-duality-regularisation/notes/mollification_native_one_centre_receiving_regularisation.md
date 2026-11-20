# Native one-centre regularization and actual finite receiving refreshes

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **OCR34**.
Status: a source-first finite-scale estimate for the literal native
field, with an unchanged-law finite-mark realization. It supplies
velocity receiving coverage at actual source positions. It does not
give spatial endpoint overlap or the material derivative of a changed
profile at new sources.

Complete inputs read: literal ZBU32
**13364903477669cc33c67f721b252a011b191c57**; GOT34/GST34;
TDP34/TNF34; RPR34 and RSP34; PFR34
**c4a31c4f62e1f4e3e0adf9e08c9aeda5859064f4**; and the complete
older NDS28 **aa000806bb00d8f7be73fe735afcc5955486c05d** and
QPD **4a6b337eb1df522ac9150b041a67d0f05e910099**. The older
absolute derivative budgets and recent-cohort caps are not claimed
as new here. The new interface uses literal one-sided native slacks
to regularize W on receiving fibres, without controlling an adjoint
density or promoting the dual residual itself.

## 1. One source controls a bounded receiving-velocity ball

Fix compact source-position radius X and velocity radius V>=1.
Let j be large enough that all points with |x|<=X and |v|<=3V lie
inside the original approximation box with constant cutoff delta_j.
The native literal fields are

    F_i=alpha H_i=i+(1-2i)W_j+G_i+E_j>=0.         (O1)

On this fixed receiving compact the verified barrier bounds give

    i+(1-2i)W_j(t,x,u)>=-C_(X,V)alpha-delta_j,
                                      |u|<=3V.  (O2)

The constant is independent of j and small alpha. No exterior
receiving value has been replaced: O2 is used only on the declared
compact, while the absolute curvature below retains ALL marks.

Define the original complete absolute paired curvature

    A_W(t,x,v)=int |delta_w^2 W_j(t,x,v)|nu(dw),
    nu(dw)=c |w|^(-d-sigma)dw.                    (O3)

For a source |v|<=V and a receiver u in B_V, its reflected partner
2v-u lies in B_(3V). Put `f_i=i+(1-2i)W_j`. The exact pair identity
and the lower bound at the partner yield

    f_i(t,x,u)
       <=|delta_(u-v)^2 W_j(t,x,v)|
                           +2f_i(t,x,v)+C_(X,V)alpha+delta_j.

Use `f_i(source)<=F_i(source)+c0 alpha` and O2 at the receiver.
Since normalized Lebesgue measure gamma_V on B_V satisfies
`gamma_V(du)<=C V^sigma nu(d(u-v))` for |u|,|v|<=V, this proves

    int_(B_V)|W_j(t,x,u)-i| gamma_V(du)
       <=C V^sigma A_W(t,x,v)
                         +2F_i(t,x,v)+C_(X,V)alpha+Cdelta_j. (O4)

No absolute first-increment or gradient estimate for W was assumed.
The one-sided native field is what prevents an arbitrary large odd
receiving component around a low own source. The error is linear in
the complete paired curvature and in the actual own slack.

## 2. A true finite velocity mollification has full-fibre derivative bounds

Let phi be a smooth probability density supported in the unit velocity
ball, and let phi_delta(u)=delta^(-d)phi(u/delta), with 0<delta<=V/2.
Define the literal velocity mollification

    W_delta(t,x,v')=int phi_delta(v'-u)W_j(t,x,u)du.

For every integer k>=0, differentiating only the known smooth kernel
and using O4 gives

    sup_(|v'|<=V/2)|D_v^k(W_delta-i)(t,x,v')|
       <=C_(k,phi) V^d delta^(-d-k)
          [V^sigma A_W(t,x,v)+F_i(t,x,v)
                                    +C_(X,V)alpha+Cdelta_j]. (O5)

For k>0 the derivative of the constant i is zero. The estimate covers
the ENTIRE bounded receiving fibre over that source x, not only the
actual source velocity. It holds for each source centre |v|<=V;
no lower bound for its law is used.

Let M_i be any actual labelled source population and let rho_i^V be
its position marginal after restriction to |x|<=X, |v|<=V. Integrating
O5 on the original source measure therefore gives

    int rho_i^V(dt dx)
          sup_(|v'|<=V/2)|D_v^k(W_delta-i)|
       <=C_(X,V,delta,k)
          [int M_i A_W+int M_i F_i
                                +(alpha+delta_j)M_i(total)]. (O6)

The source may include physical time, a genuine live indicator, or
another stated nonnegative weight. It is never replaced by the
receiving law on the right. In particular, actual near-parallel
curvature budgets can be inserted into O6 only after being proved
on that very carrier.

## 3. The receiving ball occurs as a finite set of ORIGINAL jumps

The estimate is not only an artificial observation. Suppose the actual
full original kernel satisfies the lower stable bound ell. On sources
with |v|<=V and receivers u in B_V,

    K(t,x,v,u-v)du >= rho_V gamma_V(du),
    rho_V=c_(d,sigma)ell V^(-sigma)>0.            (O7)

Mark a subset of the original physical jumps using an independent
uniform mark and the predictable acceptance ratio of the right side
to the original kernel. This is thinning of the ACTUAL jumps; it
does not change their law. The marked jumps have compensator

    1_(|V_(t-)|<=V)rho_V dt gamma_V(du).          (O8)

Conditional on a marked source their true receiving velocity is the
common uniform ball. Their source-position and time are unchanged.
The remaining marked/unmarked split need not itself be increment
even; only the complete original law is used, and it retains its
original evenness and all its jumps. No drift is silently dropped by
constructing a new residual process.

For sources additionally restricted to the live position compact,
the exact compensator and O4 give the finite receiving estimate

    E sum_(marked S<=T, live compact source)
                        |W_j(S,X_S,V_S)-I|
       <=C int_0^T E[1_source A_W]dt
          +C rho_V int_0^T E[1_source F_I]dt
                       +C_(X,V)rho_V T(alpha+delta_j).       (O9)

The factor V^sigma in O4 cancels the V^(-sigma) marked intensity in
the first term. These are the true endpoints of original jumps,
including any subsequently retained original history. The right side
is an honest source cost, not a derivative of the original row.

There is also a strictly positive, finite probability of such a mark
on a fixed native interval when V and the position compact are fixed
large enough for the original upper-row maximal bound. Indeed the
marked counting intensity is at most rho_V, its expected count is
rho_V times the actual retained core occupation, and

    E N_T^2 <=rho_V T+(rho_V T)^2.

If that occupation is at least c T, Cauchy--Schwarz gives
`P(N_T>=1)>=c^2(rho_V T)^2/[rho_V T+(rho_V T)^2]`.
This argument uses the compensator and does not assume that the
state-thinned marked count is an independent Poisson process.

## 4. What a recent marked cohort can legitimately inherit

For a fixed physical age h, retain at most one earlier marked jump
per original path in `(t-h,t]`, for example its most recent such mark.
The unnormalized occupation cohort C_h then satisfies the PATHWISE
cap `h C_h<=mu` when normalized with the uniform-age factor 1/h.
Thus every nonnegative current source cost f obeys

    int f dC_h <=h^(-1)int f dmu.                 (O10)

This is the elementary original-law count cap already present in
QPD-type arguments. It can now be combined with the polynomial raw
posterior and native-field source errors when their carriers match.
It does not identify C_h with its birth law or a ballistic reference.

In particular O9 covers the actual birth receivers, and O10 covers
actual later source costs. An equality of those two phase carriers
has not been inserted between them. Suppressing all residual annular
proposals after a birth would cost a factor involving their full
finite-stage rate, which need not be uniform in j. Weak closeness of
the remaining small-jump path cannot test a varying rough decoder.

## 5. The remaining material/spatial obligation

O5--6 are stronger than a raw source-only statement: the mollified
literal W and all its velocity derivatives are small on complete
bounded receiving fibres in a SOURCE-WEIGHTED norm. They do not
bound `(T W)_delta` or `T W_delta` by the original source integral
of |T W|. That expression samples the material derivative at changed
velocity sources and contains the real kinetic commutator. Arbitrary
source-base dependence prevents silently applying the original
equation at those receivers with the source row.

A finite collection of the actual marked jumps supplies genuine
velocity refreshes with O9's paid receiving error. It still has to
produce a matched spatial or ballistic comparison before PFR's
two-flight argument can be used. Neither the positive mark probability
nor O10 alone supplies that comparison. This is the precise next
regularization step left by the source-first estimate.
