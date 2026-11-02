# The exact fine physical-current recursion and its retained young-age term

Date: 2026-11-02. Author: /root/signed_current.
Status: exact two-time defect identities and a signed recursion with an
explicit remaining term; independent audit requested. This combines
TLH with the inherited LSC/DPT/TSO chronology. It does not close the
fine physical-current criterion.

## FPR1. Four actual populations, kept distinct

Use the SAME actual source, clocks, fixed R and fixed positive spatial
observation of TLH. Write H=log(1/h), ell=h^theta and
l=t-s in J=[(3/2)ell,2ell]. At current time s let

    f=n_[h](s),
    p=p_l(s)=sum_(r<=s) b_r k_h(t-r) delta_(Z_s),
    q=theta n_[ell](s),
    y_l=f-p>=0.

Expectations of these path-weighted measures are understood. The actual
terminal-Doob pair is

    m_D=m+d_l,        n_D=p+beta_l,
    0<=d_l<=C l m,    0<=beta_l<=a_* m.             (FPR1)

All displayed entropies and currents use the SAME common observation
at (s,t). Actual future clock labels are retained where needed for the
Doob pair; the independent auxiliary clock builds only the Gaussian
observation. Neither f nor p is silently replaced by n_D.

Let F_f,F_p,F_D denote their psi entropies, and P_f,P_p,P_D their
STUDENT (or fixed rational) currents. Define two defects

    A_h(s,t)=F_f-F_p>=0,
    B_h(s,t)=F_D-F_p.                               (FPR2)

TLH/LAM give the observation-uniform comparisons

    A_h=F_f-theta F_(physical,ell)+O(1),
    |B_h|<=C.                                      (FPR3)

The first defect can contain the large fine entropy. It is NOT a
bounded-value defect. The second is bounded because beta_l<=a_*m
and the old addition is O(l)m, not because beta_l has small mass.

## FPR2. Exact physical balances and notation for the fine terms

For any physical numerator n, put

    S(n)=integral S_tr,obs log(1+n/m),
    O(n)=integral S_all,obs[log(1+n/m)-n/m]<=0.

The exact fine mixed-death functional is

    D_h(s,t)=integral D_[h],obs log(1+f/m),
    D_[h]=(1/H) integral_h^1 n_a da/a^2.             (FPR4)

Set D_p(s,t)=integral D_l,obs log(1+p/m), where D_l is TLH2.
The fine receiving term is k_h(0)S(f), with
k_h(0)=(h^(-1)-1)/H. No scalar multiple of F_f is substituted for
the actual mixed death D_h.

At fixed terminal t, the exact physical/current chronology is

 partial_s F_f=P_f+C_f+L_v^f+k_h(0)S(f)-D_h+O(f),

 partial_s F_p=P_p+C_p+L_v^p+k_h(l)S(p)+O(p),

 partial_s F_D=P_D+C_D+L_v^D-B_Palm.               (FPR5)

The past weight k_h(t-r) has NO death as s varies at fixed t: the
kernel is constant for each retained past birth. Its current birth
coefficient is k_h(l). The Doob weights are actual fixed-terminal
martingales, with the inherited postweight state term and separate
incoming Palm correction. These are precisely the conventions of
LSC3--4 and DPT/DHC8.

At fixed current s, physical f is independent of the terminal time,
whereas the past numerator has derivative -D_l. Thus

    partial_t F_f=-L_tilt^f,
    partial_t F_p=-D_p-L_tilt^p,

    partial_t A_h=D_p-L_tilt^f+L_tilt^p.             (FPR6)

All parameters of the base observation and the master cutoff remain
fixed. These are distributional two-time identities in the inherited
positive-observation setting, not derivatives taken after selecting
a moving covariance scale.

## FPR3. The strongest direct recursion has one displayed remaining term

Subtract the first two equations of FPR5 and solve for the physical
current difference. This gives the EXACT identity

 P_f-P_p=partial_s|t A_h+D_h-k_h(0)S(f)+R_phys,       (FPR7)

 R_phys=k_h(l)S(p)-(C_f-C_p)-(L_v^f-L_v^p)
                                          +O(p)-O(f).

Every term of R_phys has an already paid absolute integrated bound:

    |R_phys| <=_(integrated) C_R[1+1/(H ell)].       (FPR8)

Here the state contributions have the physical RCC bound, each
vertical common heat is bounded by C_R times its recent mass, and
S_tr,obs<=C_R m_obs gives k_h(l)S(p)<=C_R/(H ell).
Finally

    0<=O(p)-O(f)<=C_R mass(f-p)<=C_R,

by the derivative of log(1+r)-r and the old-source domination. These
payments use no native-to-observed entropy-loss contraction.

For a smooth nonnegative physical-time test chi and a normalized
nonnegative lag weight w_ell supported in J, define the remaining
young-age expression

 Y_(h,ell)=int int [-chi'(s)w_ell(l)+chi(s)w_ell'(l)]
                                       A_h(s,s+l) ds dl
           +int int chi(s)w_ell(l)
                      [D_h(s,s+l)-k_h(0)S(f)(s,s+l)] ds dl.     (FPR9)

The two derivative terms are exactly the weak pairing of
partial_s|t A_h, since partial_s|t=partial_s|l-partial_l. Thus FPR7
and TLH16 give the explicit signed physical-current recursion

 int int chi w_ell P_(physical,h)(s,s+l)
   <=theta int int chi w_ell P_(physical,ell)(s,s+l)
       +Y_(h,ell)
       +C_(R,I,chi,w)[1+(1+log H)/(H ell)].          (FPR10)

Both physical families in FPR10 use the same observation. The coarse
current is not evaluated at a separately chosen larger lag. Therefore
iteration across changing auxiliary observations would require another
paid comparison; it is not supplied by this formula.

There is a useful equivalent form keeping the tilted heat explicit.
Use FPR6 and integrate the simultaneous physical-time derivative of A_h:

 Y_(h,ell)=-int int chi' w_ell A_h
     +int int chi w_ell [D_h-D_p-k_h(0)S(f)]
     +int int chi w_ell [L_tilt^f-L_tilt^p].         (FPR11)

For sharp physical-time or lag strips the corresponding actual face
differences replace the derivatives of the tests. In particular the
physical-time face of A_h is favorable neither by small mass nor by
boundedness: A_h>=0, and with zero recent initial data its final face
can be positive. The fine-minus-past death difference is nonnegative.
The last heat difference is the OPPOSITE orientation from the
small-correction payment TLH8. It cannot be dropped using that lemma.

FPR9 and FPR11 are the same term, not two debts to be counted at once.
They display exactly the fine weighted death and omitted young cohort
that remain when the signed coarse comparison is inserted.

## FPR4. The future Doob defect has its own exact faces

Subtract the second equation of FPR5 from the third. The exact
fixed-terminal identity is

 P_D-P_p=partial_s|t B_h-(C_D-C_p)+B_Palm
                -(L_v^D-L_v^p)+k_h(l)S(p)+O(p).     (FPR12)

Consequently its signed strip upper bound is

 int int chi w_ell(P_D-P_p)
   <=int int[-chi'w_ell+chi w_ell']B_h
     +C_R[1+1/(H ell)+1/(sqrt(h)H)+1/(h H^2)].       (FPR13)

The state/Palm budgets are exactly LAM17 and LSC6--9/TSO. The old
source O(p)<=0 has been dropped only in its favorable upper direction.
Bounding the displayed B_h faces by |B_h|<=C gives C(1+1/ell), which
recovers the corresponding LSC budget. TLH improves the past/coarse
portion but does not remove this future-defect face by itself.

The terminal derivative of B_h can be written explicitly too. Before
the common observation let dot d be the terminal derivative of the
old addition and write dot beta for that of the future recent part.
Then, with r_D=(p+beta)/(m+d) and r_p=p/m,

 partial_t B_h=W_B-(L_tilt^D-L_tilt^p),              (FPR14)

 W_B=int dot d_obs[log(1+r_D)-r_D]
       +int dot beta_obs log(1+r_D)
       -int D_l,obs[log(1+r_D)-log(1+r_p)].

The same common observation is used in every displayed term. FPR16
below gives dot beta directly from the actual source-rate martingale.
For the single old A flag, d=(1-exp(-lambda_A l/2))W, so dot d>=0
and dot d<=C m. Formula FPR14 retains the possibly different old
denominators; it does not silently replace r_D by r_p.

## FPR5. Exact source history of beta and its order-one mass

Let g_r be the bounded ACTUAL accepted birth compensator rate,
0<=g_r<=a_*. In PRV/TSO's retained full-clock filtration put

    M_s(r)=E[g_r | actual history through s, full B clock].

Use the same one Hilbert-valued source martingale as LAM8. The future
Doob weight is exactly

    R_s^t=integral_s^t k_h(t-r)M_s(r)dr.             (FPR15)

It is a conditional running reward, not a future raw count. At fixed
s its terminal derivative is the Bochner/L1 derivative

 partial_t R_s^t=k_h(0)M_s(t)
                         +integral_s^t k_h'(t-r)M_s(r)dr.       (FPR16)

At fixed t its semimartingale differential is

 d_s R_s^t=-k_h(t-s)g_s ds
              +integral_s^t k_h(t-r)d_s M_s(r).       (FPR17)

For fixed h the kernels and their derivatives are integrable; these
identities follow first for finite source/clock approximations and
then by the same Hilbert martingale passage as TSO. Adding the actual
past birth weight cancels the displayed finite-variation term in
FPR17, giving the full terminal Doob martingale. Their phase measures
give dot beta in FPR14 after the prescribed observation/coarsening.

There is also a precise actual small-window asymptotic. Put

    a_(h,l)=integral_0^l k_h(u)du=1-theta+O(1/H),

uniformly for l in J. On any fixed buffered physical-time strip,

 sup_(l in J) integral E|R_s^(s+l)-a_(h,l)g_s| ds
   <=sup_(0<=tau<=2ell) integral E|g_(s+tau)-g_s|ds
   ->0 as h decreases to zero.                     (FPR18)

Conditional Jensen proves the inequality; g_s is measurable at the
current history. The limit is ordinary L1 continuity of translations
of the bounded measurable function g on time times the original
probability space. It asserts no algebraic rate. Hence

    R_s^(s+l) ->(1-theta)g_s in L1(ds dP),           (FPR19)

uniformly over the comparable lag strip. Common positive observations
preserve the resulting total-variation convergence of phase measures.

For the fixed positive source, integral E g_s ds is positive. Thus
the future Doob addition has asymptotically order-ONE total mass,
not O(1/H). It cannot be put into TLH's small b_l category merely
because the past/coarse correction has mass O(1/H). Subtracting the
explicit pre-source population (1-theta)g_s produces only a rate-free
o(1) remainder and leaves that population's own current/derivative.
No regularity of this Borel source rate has been added.

## FPR6. Combining through Doob cancels its defect, rather than closing Y

For completeness subtract the first equation of FPR5 from the third.
Since F_D-F_f=B_h-A_h, one obtains

 P_f-P_D=-partial_s|t(B_h-A_h)+(C_D-C_f)-B_Palm
              +(L_v^D-L_v^f)-k_h(0)S(f)+D_h-O(f).   (FPR20)

Adding FPR12 to FPR20 cancels B_h, the Palm term, the Doob state
operator and the Doob vertical heat EXACTLY, and returns FPR7.
Therefore the strongest exact recursion for the physical fine current
is FPR10: inserting separate absolute estimates for both Doob transfers
would only add avoidable remainder budgets. It cannot remove Y_(h,ell).

The fine mixed death in Y is the same one in the original physical
entropy equation. The observation-uniform value relation FPR3 puts
the fine entropy itself into A_h. Estimating those two pieces through
that same balance would return the critical leading term with
coefficient ONE, rather than producing a strict entropy recursion.

The next concrete mathematical obligation is a signed upper estimate
for the displayed Y_(h,ell), with a gain not obtained by substituting
the original fine entropy equation, or an independently paid fine
physical current. The actual positive source, all endpoints, the
observation order and the future-source history have been retained.

## FPR7. A crude C/h bound IS paid, but it is not the missing gain

The remaining term is not numerically uncontrolled at fixed h. The
actual cap and bounded source rate give, before and after every common
observation,

    f<=k_h(0)m,             mass(f)<=C,
    mass(D_[h])<=C k_h(0)<=C/(hH).

Since psi(r)<=r log(1+r),

    0<=A_h<=F_f<=C log(1+k_h(0))<=C H,
    0<=D_h<=C H/(hH)<=C/h.                         (FPR21)

The nonnegative receiving term can be discarded for an upper bound
in FPR9. Using ||w_ell'||_1<=C/ell gives

    Y_(h,ell)<=C[H/ell+1/h]<=C_theta/h.              (FPR22)

In fact the same bound holds for |Y_(h,ell)|, because the source
domination gives k_h(0)S(f)<=C_R/(hH). This is a fully paid crude
estimate in the inherited physical-weight scope. It uses the whole
fine cap; it supplies no strict entropy improvement.

Two distinct scope issues prevent mistaking FPR22 for a resolution.

First, a coarse-current estimate obtained from a full auxiliary Gram
at l comparable to ell=h^theta pertains to that DIAGONALLY OBSERVED
family. Even if a polynomial coarse bound is absorbed into C/h by
choosing a sufficiently small fixed theta, its Gaussian position noise
vanishes only together with h. The original source contradiction
requires removal of base observation and the future lag at EACH fixed
h, followed by h decreasing to zero. TSE gives escape from the exact
carrier, not from its simultaneously shrinking observed neighborhoods.
The weak limit of a moving observed family does not supply the needed
uniform-integrability statement relative to the one fixed exact-base
old measure. No quantitative graph-visibility rate has been proved.

Second, FPR concerns LOGARITHMIC AGE MIXTURES. Their exact entropy
death is D_h in FPR4, not F_f/h. Therefore a C/h bound on their
physical current cannot be inserted into the exponential-age FSC
criterion. Even LAM's stronger nonlinear estimate

    D_h>=F_f+(H/2)F_f[exp(F_f/N_f)-1]

combined with a C/h budget permits entropy growing proportionally
to H. For example, with bounded positive N_f, the value
F_f=N_f(1-epsilon)H satisfies the resulting scalar upper budget for
each fixed epsilon>0 and all sufficiently large H. This is a check
of what the inequalities permit, not an actual kinetic example.

With no auxiliary Gaussian observation, a crude C/h integrated
Student-current bound for the logarithmic mixture can already be
read directly from its physical entropy balance, cap, exact death
mass bound and endpoint value O(H). That observation reinforces the
same distinction: the missing result is a closing entropy/current
gain with the correct age death and observation limit, not merely
the crude numerical bound FPR22.
