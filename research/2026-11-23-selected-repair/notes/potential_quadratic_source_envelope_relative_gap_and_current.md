# A quadratic source envelope retains the Gaussian floor and has a relative gap

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **QSE37**.
Status: proved same-prior variational current, native endpoint and relative
large-mark inequalities for a NEW objective. The full small-mark relative
clock and complete rough-row/copy comparison remain open.

## 1. Why use this envelope

PCM37, `potential_capped_material_price_variational_current_and_endpoints.md`,
exact `417c2c8b4157595e6605f38bdbcd1c632be91165`, independently audited
at `03ae6567925060277c6774dd6ab8ee843fde6cd1`, caps the material price
linearly. It preserves BRH but a bounded absolute price need not be
proportional to a very small source feature. A squared-feature linear
cap has the opposite difficulty: its natural completion subtracts a
square of the optimized square-root feature, losing part of BRH's
affine-score reserve. Neither older construction is erased here.

The quadratic source infimum below has a price proportional to the
ORIGINAL source feature and an additional positive receiving square.
The root independently reconstructed the relative-gap identity after
the objective was communicated. This shared contribution is explicit.

The power receiving source is RCD37,
`445f86586419687d3687c5f6a24e4fb1b6f72060`, audited at
`fbac3e00ba3dc07146bae90978323880661bb3d1`. BRH37 is
`3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, audited at
`8b3b55c16a2cf36b6f9eef8397162c37833677eb` and
`b86170073b4fb72033fa2e21451333051ef418ba`. Use VSL37's literal
native fields and source constraints, `2e9f66627ea66e4c359768e9340fdaa44491b746`,
with audit `a82520906316c53dc24b79808e63cf842ae925ea`. A new actual
raw law for THIS objective is required; CPL37's linear-cap law is not
silently substituted.

## 2. Joint variational definition and exact source stationarity

Let mu be one finite prior, K=K_Gamma a positive Gaussian, P=K*mu,
`0<p<=1/4`, `m=2/p`, and `0<=v<=1`. Fix k>0, independently of p;
k=1 is allowed. Set `c=(k+1)/k` and

    N_p(s)=int P^(1-p)[K*(s^m mu)]^p,
    Q_k(v)=c inf_(s>=0)[N_p(s)+k int(v-s)^2 dmu].        (Q1)

For two slots sum Q1 with the same P. The source decision s is a
function of the original source only, independent of hidden output
and physical receiving mark. The exact joint loss before minimizing is

    c int mu(dz) K(y-z)
       [p s(z)^m f(y)^(2-m)+(1-p)f(y)^2+k(v(z)-s(z))^2]dy. (Q2)

It is jointly convex in v,s,f. The output minimizer is
`f=(K(s^m mu)/P)^(1/m)`. For a nonzero slot write

    A=K(s^m mu), R=A/P, B=K(R^(p-1)), J=K(R^p),
    C=s^mB, eps=p/(2-p),
    pi_s=2s^(m-1)B.                                    (Q3)

Source stationarity is exactly

    pi_s=2k(v-s),
    s+(B/k)s^(m-1)=v,
    0<=s<=v,
    pi_eff=c pi_s=2(k+1)(v-s)<=2(k+1)v.                 (Q4)

The middle equation has a unique nonnegative solution for each finite
positive B and v. The original objective is strictly convex in s;
the fixed-prior optimizer is unique. The same relaxed-measure argument
as for PCM/CPL supplies existence; the detailed weak-prior and actual
law passage belongs to the separate QSE law construction. Zero slots
are interpreted by the bounded limiting Euler continuation below.

The exact ORIGINAL-mu Euler test is

    Psi=c[(1-p)J+pC+k(v-s)^2].                         (Q5)

Since `C=k s(v-s)` by Q4 and R<=1, it is globally bounded:
`0<=Psi<=c(1+k v^2)`. For two disjoint slots `v_0^2+v_1^2<=1`,
their sum is at most `c(2+k)`. At a vanished slot its canonical raw
continuation is `c k v^2=(k+1)v^2`; it is not a positive artificial
colored density. At a source where v=0 the material price is zero.

## 3. The receiving square is favorable, and BRH remains intact

Let h=Lw be an oriented actual physical shift, write primes for its
true receiver, and put r=v-s. The native-v completion is

    P_Q=Psi'-Psi-pi_eff(v'-v).

Using `pi_s=2kr` gives the exact identity

    P_Q=c P_power,s+c k(r'-r)^2,
    P_power,s=(1-p)(J'-J)+p(C'-C)-pi_s(s'-s).           (Q6)

Thus the new envelope adds a positive receiving square; it does not
subtract the square of s. Every native receiver, source constraint
and full stable tail stays in the identity. No derivative of an
auxiliary source history is introduced.

RCD gives, with the old B and C,

    P_power,s=S+E_rec,
    S=(1-p)(J_h-J)+(2-p)C[1-(B/B_h)^eps],
    E_rec=p B_h D_m(s_h,s(B/B_h)^eps)>=0.               (Q7)

The positive constant physical floor therefore has exactly BRH's
full stable reserve, multiplied by c:

    c_1 a p^(sigma/2)kappa^(sigma-2)V_L
             -C_1 a p^(1+sigma/2)kappa^sigma mu(1),    (Q8)

where `V_L=p(1-p)int P R^p|L^T grad log R|^2`, and constants absorb
the fixed c. The rough-row reassignment covariance is unchanged in
form, with the actual optimized feature s. It is not discarded here.
One can allocate half the constant background to Q8 and keep the
remaining positive row for a separate relative-current estimate.

The literal deterministic covariance derivative is also unchanged:
the variational envelope cancels the source-s derivative. For DGI,

    Copy_Q=-c(p A_scale/2)tau^(2/sigma-1)V_L.            (Q9)

The complete material formula is

    Q_k'=int q P_Q dmu dnu_sigma+int pi_eff A_qv dmu+Copy_Q. (Q10)

Use finite symmetric annuli first if needed. The new canonical source
is a smooth implicit function of B,v at a fixed positive band, and
the matched raw Euler test is the actual test in the law passage.
No separately divergent gain/loss or fictitious s-dynamics is used.

## 4. A nonnegative Euler gap and exact control of the price defect

Define the old pointwise Young loss and its Gaussian mean by

    ell(s,f)=p s^m f^(2-m)+(1-p)f^2-s^2>=0,
    g_0(z)=(1-p)J+pC-s^2=int K(y-z)ell(s(z),f(y))dy.    (Q11)

The native raw Euler gap is

    g(z)=Psi(z)-v(z)^2
        =c g_0(z)+c(k+1)(s-v/c)^2
        =c g_0(z)+(1/k)(pi_eff/2-v)^2>=0.             (Q12)

Also, exactly,

    pi_s/2-s=pi_eff/2-v=-(k+1)(s-v/c),
    int g dmu=Q_k(v)-int v^2 dmu.                     (Q13)

These identities are the feature of the quadratic envelope needed
for a relative loss estimate. A bounded absolute material price
alone would not imply them at very small v.

For completeness the scalar Young loss controls a squared decision
error uniformly in p:

    ell(s,f)>=(1-p)(s-f)^2.                            (Q14)

To verify this for f>0 put t=s/f. The difference divided by f^2 is
`t[p t^(m-1)-(2-p)t+2(1-p)]`. The bracket is nonnegative by convexity:
it and its derivative vanish at t=1, since `p(m-1)=2-p`.
Combining Q12 and Q14 controls the bounded observed decision error
`int K(v-c f)^2` by a fixed k-dependent multiple of g, uniformly
for `0<p<=1/4`. This is a loss comparison, not a replacement of the
actual optimized decision in its derivative.

## 5. Exact relative lower bound for every receiving mark

The relaxed power completion S in Q7 is the minimum over an
unconstrained receiving source value x>=0 of

    (1-p)(J_h-J)+p B_h x^m-pC-pi_s(x-s).               (Q15)

For every x, pointwise Young and Gaussian averaging give
`(1-p)J_h+p B_h x^m>=x^2`. Minimizing the resulting quadratic proves

    S>=-g_0-(pi_s/2-s)^2.                              (Q16)

This keeps the whole Gaussian receiving distribution; it makes no
posterior law or source-action substitution. Equations Q6-Q7 and
Q12-Q13 now imply the all-p, all-mark, sourcewise bound

    P_Q(z,h)>=c S(z,h)>=-(k+1)g(z).                    (Q17)

There is no 1/p loss and no low-amplitude exception. In particular
the negative contribution of every mark region of finite stable
mass is bounded by that mass times the actual nonnegative gap.
This is a genuine relative LARGE-MARK bound. It cannot be integrated
through zero marks, where the stable measure has infinite mass.

A useful exact decomposition identifies the missing small-mark
question. Put `t=B_h/B`. Then

    S=int[K(y-z-h)-K(y-z)]ell(s(z),f(y))dy
      -(2-p)C[t^(-eps)-1+eps(t-1)].                   (Q18)

The bracket is nonnegative. The first term acts on the nonnegative
old Young loss; the second is the genuine adaptation of the source
minimum. Dropping it would be an error. Any relative small-mark
proof must control this exact term or retain an allocated receiving
square that pays it. Q17 does not provide its quadratic mark factor.

## 6. Native fine and coarse endpoints, with no additive floor

Let U=int v^2 dmu. Jensen gives `N_p(s)>=int s^2`. Minimizing the
resulting pointwise quadratic in s shows `Q_k(v)>=U`. Conversely
test Q1 with `s=v/c=k v/(k+1)`. Two-homogeneity gives exactly

    0<=Q_k(v)-U<=k/(k+1)[N_p(v)-U].                   (Q19)

Thus UPF's genuine fine endpoint, its native scalar floor and its
parameter order transfer without an extra constant from c. The
original baseline U is retained. It is not replaced by int s^2.

At the literal two-atom entrance, let own masses w_i sum to one and
own native features be t_i. Write

    A_i=int P^(1-p)(w_i K_i)^p,     w_i<=A_i<=1.

The original slot is `N_i=A_i t_i^2`. The source infimum is a scalar
quadratic, with `s_i=k w_i t_i/(A_i+k w_i)`. Therefore its new gap is

    Q_i-w_i t_i^2
       =[k w_i/(A_i+k w_i)](A_i-w_i)t_i^2.             (Q20)

If w_i>=w_*>0, the bracket is at least
`k w_*/(1+k w_*)`. Hence the inherited coarse gap remains uniformly
positive, at a fixed structural factor. NPR's exact native entrance
factorization still permits fixing the native field stage before p.
No evolved cohort has been replaced by two atoms in this statement.

Q1 is monotone in v>=0. Its derivative Q4 also gives the legitimate
same-prior value comparison

    |Q_k(v)-Q_k(w)|<=(k+1)int|v^2-w^2|dmu
                              <=2(k+1)int|v-w|dmu.    (Q21)

Use monotone interpolation or positive regularization at a zero slot.
Thus the native-to-immutable-tag comparison remains available with
the actual own-feature defects. It is a value comparison and is not
differentiated to produce a current identity.

## 7. Current resources and the remaining precise gate

The new native material gradient is at most `2(k+1)v`. On its OWN
source-feasible actual law, the pooled unweighted native action
therefore pays its material/source absolute variation. The original
baseline energy has the same true source/chain-birth ledger as before.
For example subtracting U from Q10 exactly produces the additional
terms `(pi_eff-2v)A_qv` and minus the full q-energy of v; those must
be covered by the actual native ledgers, not discarded.

The positive BRH floor Q8, the true receiving surplus in Q7, the
extra quadratic receiving term in Q6, and the source resources are
distinct pieces with a declared allocation. The relative bound Q17
is also valid for a remaining positive physical row after part of
the constant floor has been reserved. What is not yet proved is a
full stable small-mark estimate for that remaining row with the
required relative or vanishing clock. In particular Q18 retains the
nonnegative source-adaptation debit. No regularity sector or complete
contradiction follows from the large-mark bound alone.
