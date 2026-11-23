# A same-law height hierarchy and its exact Euler derivative

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **HHD35**.
Status: proved source/current/hierarchy identities; independent audit
requested. No integration of the unresolved small-mark headroom current
or target closure is claimed.

## 1. Keep one actual DCC law and the native history

Use DCC35 and PGC35 with their audited exact sources
`5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6` and
`d51f6af0382a6a33828fdc439d07c9addbe04fd8`.
On ONE conservative calendar law with generator A=Y+L_q and
0<delta<=a<=q<=b, with q even in its mark,

    0<=f_i<=H_max,  max(f_0,f_1)=H_max,
    A f_i+delta J_(f_i)<=C,
    A f_i+delta J_(f_i)<=0 on f_i=H_max,            (H1)

with the original full receivers. Its pooled gray height
D=f_0+f_1-H_max obeys

       E D(t)+delta E int_0^t(J_(f_0)+J_(f_1))ds<=d_0+Ct.         (H2)

The initial d_0 is retained. Root's GRC35 countertest,
`root_positive_gray_reservoir_clock_countertest.md`, exact
`7abbf7586522f9c0f9b2cbf8a0b65e1390ce664a`, was read completely before
this note. It excludes an abstract source-only entropy closure which
forgets a positive initial gray reservoir. HHD does not assert one.

The root proposed height-level telescoping to address JNR's remaining
high-headroom source region. The identities below implement the height
levels without replacing the actual law or its original caps.

## 2. Every lower level gives a legal field color on the same law

For 0<L<H_max and k>=4 set

    u_(i,L)=(1-f_i/L)_+,       w_(i,L)=u_(i,L)^k.    (H3)

The weights w are classical through the cutoff because k>=4. Their
positive supports are compact and disjoint, uniformly separated in
time at a fixed classical stage and fixed L<H_max. The active input
levels themselves may have corners; no generator is applied to that
corner without retaining the smooth power or the exact receiving
formula.

At a source f_i<L the convex chain formula gives

    A w_(i,L)>=-(kC/L)u^(k-1)
       +(k delta/L)u^(k-1)J_(f_i)
       +int[w'-w+(k/L)u^(k-1)(f_i'-f_i)]q nu.      (H4)

The final integrand is nonnegative by convexity of
s maps to (1-s/L)_+^k. At f_i>=L the derivative of that function
vanishes, and the complete source is simply int w' q nu>=0.

For a positive actual Euler backprojection phi, the source-completed
paired product in H4 is

    (q/2)[w^+phi^++w^-phi^--2w phi
                       +(k/L)u^(k-1)phi delta_w^2 f_i]
          +(k delta/(2L))u^(k-1)phi |delta_w^2 f_i|. (H5)

This is the paired mark density; its full nu integral is the current.

Let ftilde=min(f_i,L). At the active source,

    delta_w^2 f_i=delta_w^2 ftilde
                         +(f_i^+-L)_++(f_i^--L)_+,
    delta_w^2 ftilde=-L delta_w^2 u_(i,L).          (H6)

Thus H5 is bounded below by the exact constrained power current
FPC15--17 for u_(i,L), plus the favorable true over-level receiving
term

    ((q-delta)k/(2L))u^(k-1)phi
                            [(f_i^+-L)_++(f_i^--L)_+].           (H7)

Indeed, with A=delta_w^2 ftilde and B the nonnegative over-level
sum, q(A+B)+delta|A+B|>=qA+delta|A|+(q-delta)B.
This retains the exact truncated-field paired reserve. If that reserve
is dropped instead, coefficient q may be retained in H7. In either
case no original over-level receiver is replaced by an artificial exit. In
particular the near-saturated full-ratio JNR35 estimate applies at
every level L on this SAME law, with exactly its stated source
condition. No new annular selector or held coefficient is needed.

## 3. The scalar source and the entropy derivative in the level

For one common Gaussian observation define

    P=K mu,  a_(i,L)=K(w_(i,L)mu),
    R_L=P^(1-2p)a_(0,L)^p a_(1,L)^p,
    E_L=int R_L,   phi_(i,L)=K^*[p R_L/a_(i,L)],
    0<p<=1/4,       k>=1/p.                        (H8)

FPC's conditional Jensen argument applies literally. The total scalar
source debit is bounded by 2kp C M/L, or more precisely by VPC's

    2kp C M^(1/(kp)) E_L^(1-1/(kp))/L.             (H9)

All levels use the same P, mu, q, original f_i, and their actual
history. Only the deterministic field weight changes.

On f_i<L define

    b_(i,L)=k f_i/(L-f_i),
    h_(i,L)=(k-1)log[1/(1-f_i/L)].                 (H10)

The products with w extend by zero at and beyond f_i=L. Direct
differentiation of the power gives the exact identity

    partial_(log L) w_(i,L)=b_(i,L)w_(i,L),
    partial_(log L)E_L
       =sum_i int w_(i,L)phi_(i,L)b_(i,L)dmu>=0.    (H11)

Since exp(ell)-1>=ell,

               b_(i,L)>=h_(i,L).                  (H12)

Consequently, for every eta>0, the actual Euler-weighted headroom
mass obeys

    sum_i int w_(i,L)phi_(i,L)
                           1_(h_(i,L)>=eta)dmu
                 <=eta^(-1) partial_(log L)E_L.    (H13)

This is an exact singular-test identity at the same observer; it
does not use an unweighted gray-mass substitution. The ordinary gray
ledger H2 still bounds the source mass of these sets, but H13 is a
different, directly Euler-weighted resource.

## 4. An actual full outer-tail estimate

The constrained scalar always obeys

    psi_(k,1/u)(s)>=-1-k(1/u-1)=-1-b_(i,L).

Therefore, on any outer mark set |w|>R, the complete active receiving
current is bounded below by

    -C_(d,sigma)b R^(-sigma)
           [sum_i int w_(i,L)phi_(i,L)dmu
                         +partial_(log L)E_L]
     =-C_(d,sigma)b R^(-sigma)
                              [2p E_L+partial_(log L)E_L].       (H14)

Inactive receiving births and H7 only improve this bound. This is
an ordinary full stable outer-tail calculation with all true
receivers. It is not a small-mark estimate: using its constant
integrand down to w=0 would be divergent and invalid.

## 5. The exact telescoping identity and its remaining limitation

For fixed 0<L_0<L_1<H_max and r>0,

    int_(L_0)^(L_1) L^(-1-r) partial_(log L)E_L dL
      =[L^(-r)E_L]_(L_0)^(L_1)
                      +r int_(L_0)^(L_1)L^(-1-r)E_L dL.         (H15)

The boundary has the displayed sign. In particular a negative
headroom derivative in a lower current bound produces an adverse
upper-level boundary and an r-weighted entropy clock. Neither term
is silently omitted. This is why a naive integration over levels
does not itself resolve the terminal clock.

HHD supplies the common-law hierarchy, its favorable over-level
receivers, the exact Euler headroom derivative, and an honest outer
tail estimate. The complementary SMALL-mark current and the
simultaneous terminal/height parameter order remain to be proved.
The initial native gray budget must remain in any use of those
identities. No abstract source-only closure or new Holder range is
claimed here.
