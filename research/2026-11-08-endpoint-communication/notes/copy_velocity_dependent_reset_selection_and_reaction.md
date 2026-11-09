# Resetting the copy velocity moves its dissipation into the age reaction

Date: 2026-11-09. Author: `/root/cohort_decoder`, following the
copy-dependent-source test proposed by `/root`. Abbreviation: CDR.
Status: auxiliary identity and failed cancellation, independent audit
requested. No target conclusion is asserted.

## 1. Exact inputs and unchanged physical law

Use ONE conservative physical law, with immutable initial tag I,
X'=V, bounded initial velocity, no continuous velocity martingale,
zero symmetric-truncation velocity drift and predictable increment-even
stable bounds. The TSC law Q in RTC is permitted; it is not identified
with the original MRP martingale law P. Every source below is a marking
of existing jumps of this SAME physical law.

The exact copied density k_tau(z,c), where z is copy position and c
is copy velocity, is the independent reflected stable kinetic copy.
Its amplitude is A>0 and its spatial scale is ell_tau comparable
to tau^(1+1/sigma). Use its exact backward kernel equation

    partial_tau k_tau = c.grad_z k_tau + A L_c k_tau, (CDR1)

where L_c is the unit isotropic sigma-stable generator. The following
sources were read for the precise kernel, current and score interfaces:

| Input | Git blob |
|---|---|
| SFC, `../../legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md` | `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967` |
| ISS, `../../legacy-root/notes/2026-10-27a/stable_copy_interval_score_source_check_20261027a.md` | `b9622a2d549f9a27696336b54724d206522d3da1` |
| CST, `../../2026-11-03-window/alternative_centered_source_age_spatial_current_transfer.md` | `884c5052649665bcac71244547ff76267aeabbb1` |
| RSC, `../../2026-11-03-window/alternative_reset_source_spatial_current_cancellation.md` | `b3e36907824075263398e3104cde262d2a70e309` |

ISS3--4 give, in particular, |grad_z k_tau|<=C ell_tau^(-1)k_tau
and the corresponding second derivatives. Integrating these bounds
in z at fixed c gives the slice derivative bounds with factor equal
to the copy-velocity marginal density. No density theorem for the
physical predictable row is used.

Fix a smooth even compactly supported probability g0, and a bounded
C2 mean m(v,c), with bounded derivatives, Lipschitz in v uniformly
in c. Choose B so every density

    Gamma_(v,c)(w)=g0(w-m(v,c))                       (CDR2)

is supported in |w|<=B. Choose a constant positive rate kappa so
small that kappa sup(g0)1_(|w|<=B) is below the physical lower
stable floor. This pays a COMMON dominating channel as well as
each selected channel. All constants below retain B,m,g0,kappa.

## 2. A coherent actual marking and the averaged age weight

Enlarge the physical space by an independent whole copy path and
independent marker uniforms at physical jumps. The independent copy
path may be revealed initially for this marking construction; it
does not alter the physical law or its martingales. At fixed tau,
mark a physical jump w at time s with probability

    a_s(c,w)=kappa Gamma_(V_(s-),c)(w)/K_s(w),
    c=C_tau^v,                                       (CDR3)

where K_s is the actual full physical jump density. The rate of the
marked channel, conditionally on the copy and the physical prehistory,
is exactly kappa. No tag-dependent total-rate flag occurs. The full
physical row remains even; its separately marked source need not be.

Use the SAME marker uniforms for all c. Since a_s(c,w) is bounded by
the copy-independent dominating-channel acceptance, every selected
source is a subset of that actual finite dominating channel. This
simultaneously bounds all source ages by its copy-independent age.

At each tau form the usual unnormalized seeded exponential age

    T_h^tau(t)=kappa e^(-t/h)
                  +h^(-1)sum_(selected source s<=t)e^(-(t-s)/h).

Averaging only the marker uniforms gives the smooth c-dependent
weight

    S_h(t,c)=kappa e^(-t/h)
       +h^(-1)int_(0,t] e^(-(t-s)/h)a_s(c,w)N(ds,dw), (CDR4)

where N is the ORIGINAL physical jump measure. This replacement
is exact for every linear population or current expectation below.
It is not a replacement of physical paths or their future law.
The sums and their first two c derivatives are locally integrable:
compensation cancels K_s, the w support is fixed, and the derivatives
of Gamma are bounded and integrable uniformly in v,c.

The selected sources differ with tau. Consequently one may not
differentiate copied populations while treating T_h^tau as fixed.

## 3. The exact additional copy-selection density

Let p_i(t,tau,y)=E[1_(I=i)int k_tau(y-X_t,c)dc] be the ordinary
copied spatial density, and define the selected-age density

    P_i(t,tau,y)=E[1_(I=i)int k_tau(y-X_t,c)S_h(t,c)dc]. (CDR5)

Both have fixed tag masses: int p_i=pi_i and int P_i=kappa pi_i.
Indeed the selected count has rate kappa after conditioning on the
entire independent copy, and I remains initially measurable.

At fixed tau the physical-time source reaction is still exactly
(kappa p_i-P_i)/h, since physical X and I do not jump at a source.
For the copy derivative, use CDR1 and integrate the symmetric
translation-invariant L_c by parts. This gives the NEW density

    H_i(t,tau,y)
       =A E[1_(I=i)int k_tau(y-X_t,c)L_c S_h(t,c)dc].  (CDR6)

More explicitly, the copy transport term is div_y of the c-weighted
flux; it has no derivative of S_h because S_h depends only on c.
The remaining diffusion term is precisely CDR6. There is no omitted
product term: the spatial observation is independent of c at fixed
copy position in the integration-by-parts step.

Let J_i be the genuine selected-age observed velocity flux, including
both V_t and copy velocity c. The exact observed equation is

    (partial_t-partial_tau)P_i
        =-div_y J_i+(kappa p_i-P_i)/h-H_i.           (CDR7)

The ordinary equation has no H_i and no reaction. Each H_i has zero
spatial integral. The domination by the copy-independent age from
Section 2 permits CST4's local-moment and output-cutoff argument to
define the genuine signed currents for all 0<sigma<2, at each fixed
h and positive lower copy horizon. These limits are taken before
the age/copy diagonals. For sigma>1, ordinary global first moments
also directly supply this flux integrability.

## 4. The selection term is paid on a fixed positive-copy rectangle

Put

    G_(v,c)(w)=L_c Gamma_(v,c)(w).

Its w support is inside |w|<=B, its total variation is uniformly
bounded, and

    int G_(v,c)(w)dw=0,
    int w G_(v,c)(w)dw=L_c m(v,c).                  (CDR8)

These identities follow by integrating the smooth finite-support
mark density before applying L_c; its uniform C2 bounds justify
the interchange. The first identity is the essential cancellation.

To estimate H_i, first condition at a true physical jump and its
posthistory, then compensate the resulting prehistory/mark integral.
CDR6 becomes the signed G receiving average of the ACTUAL future
observed density, with normalized rate kappa and ages k_h. No
future event is placed inside a predictable compensator.

At source age u, compare that future to the free forecast
X_s+u(V_(s-)+w) by CST's focal test. For each fixed c, its L1(y)
error is at most C u^(1+sigma)ell_tau^(-sigma) times the
copy-velocity marginal density. This uses the ACTUAL retained
future row after the physical jump. The derivative bounds from
ISS pay the focal test uniformly. In the free term, the zeroth
order cancels by CDR8; a first-order translation estimate costs
C u ell_tau^(-1). Integrate c and then the exponential ages.
The result is

    sum_i ||H_i(t,tau,.)||_1
       <=C kappa [h ell_tau^(-1)
                         +h^(1+sigma)ell_tau^(-sigma)]. (CDR9)

The constant retains the fixed bounded mean and its derivatives.
Keeping the first moment in CDR8 instead gives a leading term
of size h||L_c m||_infinity ell_tau^(-1), plus the ordinary
second-order h^2 ell_tau^(-2) remainder. CDR9 suffices here.

In particular, on a fixed rectangle tau0<=tau<=H with tau0>0,
the normalized integrated selection term tends to zero with h.
For 0<tau0<=1 its L1 rectangle bound is at most

    C kappa[h tau0^(-1/sigma)
                              +h^(1+sigma)tau0^(-sigma)]. (CDR10)

It is therefore also harmless on RSC's sufficiently separated
power diagonal. Its smallness has been proved, not assumed.

## 5. Complete perspective identity, reaction, and all four faces

Set p=p_0+p_1, q=p_1, b=q/p, P=P_0+P_1, Q=P_1 and B_h=Q/P.
The positive seed makes P positive wherever p is positive. Define

    E=int q^2/p,    E_h=int Q^2/P,
    d_h=E_h-kappa E,
    R_h=int p(B_h-b)^2,
    H=H_0+H_1,
    S_h^sel=int[2B_h H_1-B_h^2 H].                  (CDR11)

The symbol S_h^sel is the signed selection perspective term;
it is different from the random weight S_h(t,c) in CDR4.
Since 0<=B_h<=1, its absolute value is bounded by a fixed multiple
of sum_i||H_i||_1. Applying the exact perspective rule to CDR7 gives

    D E_h=W_h-d_h/h-kappa R_h/h-S_h^sel,
    D E=W,       D=partial_t-partial_tau.            (CDR12)

In particular the age reaction has NOT been removed by the reset.

Use w(t,tau)=exp[-a(t+tau)] on [0,T] times [tau0,H]. With D w=0,
write the FOUR-face functional

    B_w(f)=e^(-aT)int_(tau0)^H e^(-a tau)f(T,tau)d tau
           -int_(tau0)^H e^(-a tau)f(0,tau)d tau
           +e^(-a tau0)int_0^T e^(-at)f(t,tau0)dt
           -e^(-aH)int_0^T e^(-at)f(t,H)dt.

The exact complete-current identity is

    W_(h,w)-kappa W_w
       =B_w(d_h)+h^(-1)int w d_h
                 +kappa h^(-1)int w R_h+int w S_h^sel. (CDR13)

The initial face is exactly zero because of the seed. The other
three faces remain in this identity. No killing is used; an
additional actual death would require its true POST-age removal
terms as in CST7.

## 6. First-order response and the double reset

Define the bounded-mean copied flux and its information current

    j_m^i(t,tau,y)=E[1_(I=i)int m(V_t,c)k_tau(y-X_t,c)dc],
    W_m=2int grad b.(j_m^1-b j_m).                   (CDR14)

The same actual-source focal argument as RSC2, performed at fixed
copy velocity c and then integrated, gives

    P_i=kappa[p_i-a_h(t)div j_m^i]+r_i,
    a_h(t)=h[1-(1+t/h)e^(-t/h)].                    (CDR15)

The L1 remainder is bounded by kappa times

    C[h^2 ell^(-2)+h^(1+sigma)ell^(-sigma)
       +h^(1+beta/sigma)ell^(-1)
       +h^(1+beta+beta/sigma)ell^(-1-beta)],
    0<beta<min(1,sigma).                            (CDR16)

The replacement of m(V_s,c) by m(V_t,c) uses its uniform Holder
bound in the PHYSICAL velocity; no evolution of c in physical
time is inserted. The copy coordinate is fixed during each
physical source-to-current comparison. The final remainder uses
only the spatial Hessian bound and the conditional beta moment
of the focal displacement: translating grad k costs at most
C ell^(-1-beta)|displacement|^beta in L1, and that moment is
O(u^(beta+beta/sigma)). When h<=ell this last term is no larger
than the preceding h^(1+beta/sigma)ell^(-1) term.

ISS's spatial score bound gives |div j_m^i|<=C||m||_infinity
ell^(-1)p_i. Thus the comparison in CDR15 is nonnegative and
at least kappa p_i/2 when h<=c_m ell. Its perspective expansion,
followed by the actual joint-L1 comparison, proves at fixed
positive copy scale

    d_h/(kappa h) -> W_m in L1 on the time/copy rectangle,
    R_h/h ->0.                                     (CDR17)

At a fixed positive physical time the first convergence holds
pointwise as well; the initial layer is retained through a_h,
with int_0^T|1-a_h/h|dt<=2h. The three nonzero faces of d_h also tend to zero after division
by kappa. Equations CDR9--17 therefore give

    lim_(h->0) W_(h,w)/kappa=W_w+int_rectangle w W_m. (CDR18)

Now take smooth radial cutoffs and the fixed bounded mean

    m_(R,S)(v,c)=-chi(v/R)v-chi(c/S)c.               (CDR19)

Each fixed pair R,S has its own paid positive source rate and
constants. If sigma>1, the full physical and copy first moments
are finite. At every fixed positive-copy rectangle their tail
bounds and |grad b|<=C ell_tau^(-1) show that, as R,S increase,
j_m tends to minus the TOTAL observed-velocity flux. Hence

    W_m -> -W,
    lim_(R,S->infinity)lim_(h->0) W_(h,w)/kappa_(R,S)=0.
                                                               (CDR20)

No assertion uniform in the vanishing source rate is needed:
the age limit is taken for each fixed bounded marking first.
At sigma<=1, this removal of both velocity cutoffs is not supplied
by the global first-moment argument. The bounded identity remains.

## 7. Where the positive copy dissipation goes

CDR20 is NOT a favorable upper bound on the ordinary current.
At exactly the same time, CDR17 gives

    d_h/(kappa h) -> W_m -> -W.                     (CDR21)

Thus the affine birth reaction -d_h/h in CDR12 supplies precisely
the positive ordinary current that the observed-velocity reset
removed from W_h. The lower information balance for the age
population must retain this reaction.

More explicitly, split the ordinary observed current as

    W=W_phys+W_copy,
    W_copy=-partial_tau E.

The latter identity follows directly from CDR1 after integrating
copy velocity: partial_tau p=div j_copy, with the corresponding
colored equation, and then the perspective rule. A physical-only
reset m=-v leaves W_copy=-partial_tau E, as in RSC17. Adding the
copy-velocity mean -c changes W_m by

    W_(-c)=-W_copy=partial_tau E.

It therefore changes d_h/(kappa h) by partial_tau E and changes
the birth reaction by the NONNEGATIVE quantity -partial_tau E.
The extra horizon-selection term has been computed and paid; it
does not justify discarding this reaction. All four rectangle
faces retain their original signs.

This test relocates the copy-information dissipation and does not
eliminate it. RTC's small PHYSICAL decoder error does not identify
these copied, source-selected posteriors: the marking itself is
correlated with the independent copy before the population is
formed. A new estimate on the actual reaction or on the complete
signed information balance would still be required for a
communication contradiction.
