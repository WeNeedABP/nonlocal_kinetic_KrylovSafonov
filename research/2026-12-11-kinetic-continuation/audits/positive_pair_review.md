# Independent review of PPD39, version 1

**Verdict — NO_GAP_FOUND.** The replacement proof yields the KOC39
occupation conclusions for $0<\sigma\le1/2$ and
$L=\sigma/\theta\le c_d$. With BFO39 and a smaller dimensional
constant it yields the original uniform Euclidean estimate in all
dimensions for $0<2s\le c_d\lambda/\Lambda$. This is a written review
of the restricted theorem. The general problem remains open.

## Sources and scope

I checked these three complete notes at the specified Git blobs.

- PPD39, `positive_pair_duhamel_linear_sector.md`,
  `8bc9f0da47fb4b849a7bfe3dbdf44d73bc7526cc`, 7,042 bytes,
  SHA-256 `18963a2dc097a24b496c1920be5327b55cb16fbb925aa32ea123584660ede9c0`.
- KOC39, `kinetic_occupation_compactness.md`,
  `468ce0fb22a01da028b84de90ea0b6638959d55a`.
- BFO39, `broad_flight_original_holder.md`,
  `c7537e36a06818053277ed0b7b95f4f158860832`.

The latter two are reconstructed in separate version-specific reviews.
Here I checked that their inputs are available under the changed
restriction. The KOC39 law has absolutely continuous integrated flight,
zero-drift finite variation pure jump velocity, and an increment-even
predictable compensator between the specified bounds. In the application
BFO39 constructs the required full laws and uses the ordinary interior
classical regularity of each individual input.

## Reconstruction

**Input loss.** The paired estimate KOC39 (3) uses only the bound on
$L$ to absorb the small-mark error, after the transport factor $1/A$
is made small dimensionally. The large-mark loss has a fixed positive
dimensional coefficient because the lower multiplier is $\sigma$.
Consequently (P1) is available without the logarithm. The dependence
of $N$ and the small-radius threshold on the tuple affects only the
additive constant.

**Before taking Fourier transforms.** At clock $u$ the time derivative
of $G_{a,b}(Y+(t-u)W,W)$ cancels its flight derivative. The bound
on the Hessian in $W$ at shifted points costs at most
$C_d(s/a+1/b)^2 K_{s,2a,2b}$, with $s=t-u$. Indeed shifts by
$|w|\le r$ move each of the scaled arguments at most one unit, and
the polynomial from two Gaussian derivatives fits in the enlargement.
Here $s/a\le1/(Ar)$ and $1/b\le1/r$. Pairing opposite marks and
integrating gives $C_d Lr^{-\sigma}$ times the enlarged kernel,
since $1/(2-\sigma)$ is uniformly bounded. For the outer annulus,
$$
  1_{R<|w|\le 2R}|w|^{-d-\sigma}
        \le C_d R^{-\sigma} G_R(w).
$$
At each sender discard the nonpositive loss and integrate this
majorant against the positive shifted test. This gives convolution
in $W$ with $Y$ fixed. Both copies obey these bounds, including with
history-dependent rows. Independence is used only after the bounds
remove the rows from the expectation.

For a nonnegative jump upper bound $H(s)$, averaging durations gives
$h^{-1}\int_0^h\int_0^l H(s)\,ds\,dl
=\int_0^h(1-s/h)H(s)\,ds\le h\fint_0^h H(s)\,ds$.
Thus the inner coefficient becomes $C_d L$, and the $k$-th outer
coefficient becomes $C_d L 2^{-k\sigma}$, without any additional
factor $1/\sigma$.

**Time cutoff.** With $D=d(p+1)$ the early interval costs at most
$C_d 2^{2N+1} r^{(N+1/2)\sigma-D}/(2N+1)$, uniformly in $j$.
For $t>2 r^{\sigma/2}$ and $s\le h$ the weight ratio is at most
$(1-r^{\sigma/2}/2)^{-2N}$, hence at most two below a tuple-dependent
threshold. The new integration variable $u=t-s$ lies in $[0,1]$.
Positivity permits enlarging its integration interval. For all larger
$r\le1$ the absolute terminal bound works by enlarging the additive
constant independent of $j$.

**Fourier multiplier.** With the convention $e^{-i(Y\cdot\xi+W\cdot\eta)}$,
change variables to $Y+sW,W$. The Gaussian factor is
$\exp(-(a^2|\xi|^2+b^2|\eta-s\xi|^2)/2)$. Convolution at fixed
$Y$ contributes exactly $\exp(-R^2|\eta|^2/2)$. This unsheared
factor is essential. The same-clock difference law contributes
$|\widehat\mu_u|^2$. The Fourier upper bounds in (P2) are therefore
positive, with no comparison of a row-dependent signed transform
to the transform of its dominating measure.

For $|\xi|\le\beta/a$, we have $a'|\xi|\le1$ and
$r's|\xi|\le 2^{-j(p-1)/(2p)}/A\le1$. Hence
$r'^2|\eta|^2\le 2b^2|\eta-s\xi|^2+2$.
This yields a Gaussian with widths proportional to
$a',\max(r',R)$. For $|\xi|>\beta/a$, use
$$
 a^2|\xi|^2+r^2|\eta|^2
 \le3a^2|\xi|^2+2b^2|\eta-s\xi|^2.
$$
Part of the exponent thus supplies widths proportional to
$a,\max(r,R)$. The remainder in the direction of $\xi$ integrates
in $s$ to at most $C/(hb|\xi|)\le C A 2^{-j/2}$ after averaging.
In either region the fixed proportional width change costs only a
dimensional constant by Gaussian comparison against the positive
difference law. Here $A$ has already been fixed dimensionally.

**Series.** For $k\le j$ discard the $R$ improvement, paying at most
$j+1$ times the corresponding $F$ terms. For $k>j$, let
$m=k-\lceil j/(2p)\rceil\ge0$. Then $2^m r'\le2^k r$ and
$2^{-k\sigma}\le2^{-m\sigma}$. This is an injective index change,
so the low-frequency sum is bounded by $S(r')$. The high-frequency
sum is bounded by $2^{-j/2}S(r)$ times a dimensional constant.
This proves (P3), including $j=0$.

The truncated suprema are finite since
$S(r)\le F(r)/(1-2^{-\sigma})$ and $F(r)\le C_d r^{-D}$.
For $\delta=1/4$, $r^\delta/(r')^\delta\le2^{-j/12}$, so
the coefficients of the unknown suprema sum dimensionally even
with the factor $j+1$. The sole unrestricted geometric sum of an
additive term may depend on $\sigma$. Substituting the $M_F$
inequality into that for $M_S$ gives an unknown coefficient bounded
by $C_d L+C'_d(1+L)L$, absorbable by a dimensional threshold
independent of the truncation. This proves (7) on sending the lower
radius to zero.

## Application and limitations

KOC39 (4)–(5) do not require logarithmic smallness. Their dependence
on $\theta^{-2}$ is harmless in the final projection at the fixed
tuple. The argument gives the projected $L^2$ bound and strong
compactness, then strong $L^1$ compactness for full spatial
occupations from tight starts. BFO39 uses these conclusions and
the maximal bound at two scales where the tuple is unchanged, and
uses no separate logarithmic condition. Its positivity, stopping
and classical comparison arguments therefore carry over. No step
supplies a uniform threshold replacing small $L$ by arbitrary $L$,
a uniform exponent across tuples, or a joint phase density.
